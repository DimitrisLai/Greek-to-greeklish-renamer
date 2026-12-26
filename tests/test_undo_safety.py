"""Filesystem regression tests for stopped logging and dependent undo rows."""
import errno
import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

import rename_greek_to_greeklish as engine
from renamer_service import create_preview, execute_preview_report, restore_log


class UndoSafetyTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name).resolve()

    def add(self, name, data):
        path = self.root / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(data)
        return path

    def apply(self):
        preview = create_preview(self.root, recursive=True, rename_folders=True)
        return execute_preview_report(preview, preview.operations)

    def simulate_full_disk(self, mode, row=2, before_failure=None):
        # Exercise real filesystem renames, real CSV bytes and the real
        # close. Fail a specific data row, counting the header as row 1.
        original = Path.open

        class Log:
            def __init__(self, handle):
                self.handle = handle
                self.writes = 0

            def __enter__(self):
                return self

            def __exit__(self, *args):
                self.handle.__exit__(*args)
                if mode == "flush_and_close":
                    raise OSError(errno.ENOSPC, "close failed")

            def fail(self):
                if before_failure:
                    before_failure()
                raise OSError(errno.ENOSPC, "storage full")

            def write(self, text):
                self.writes += 1
                if self.writes == row:
                    if mode == "write":
                        self.fail()
                    if mode == "short":
                        return self.handle.write(text[:-3])
                return self.handle.write(text)

            def flush(self):
                self.handle.flush()
                if self.writes == row and mode in ("flush", "flush_and_close"):
                    self.fail()

        def open_file(path, *args, **kwargs):
            if path.name.startswith("greeklish_result_log_"):
                raise OSError(errno.ENOSPC, "results also unavailable")
            handle = original(path, *args, **kwargs)
            if path.name.startswith("greeklish_rename_log_") and path.suffix == ".csv":
                return Log(handle)
            return handle

        with patch.object(Path, "open", open_file):
            return self.apply()

    def test_failed_write_rolls_back_first_move_and_stops(self):
        paths = [self.add(f"{i}ά.txt", bytes([i])) for i in range(3)]
        report = self.simulate_full_disk("write")
        self.assertEqual((report.renamed_count, report.failed_count, report.remaining_count), (0, 1, 2))
        self.assertTrue(report.stopped and report.log_error)
        self.assertIsNone(report.report_file)
        self.assertEqual([p.read_bytes() for p in paths], [bytes([i]) for i in range(3)])
        self.assertEqual(restore_log(self.root, report.log), (0, 0))

    def test_flush_fails_on_final_row_without_ghost_undo(self):
        first = self.add("0,ά.txt", b"first")
        last = self.add("1ά.txt", b"last")
        report = self.simulate_full_disk("flush", row=3)
        self.assertTrue(report.stopped and report.log_error)
        self.assertEqual((report.renamed_count, report.failed_count, report.remaining_count), (1, 1, 0))
        self.assertEqual(last.read_bytes(), b"last")
        unrelated = self.add("1a.txt", b"other")
        self.assertEqual(restore_log(self.root, report.log), (1, 1))
        self.assertEqual(first.read_bytes(), b"first")
        self.assertEqual(unrelated.read_bytes(), b"other")

    def test_short_write_and_flush_plus_close_failures_preserve_committed_rows(self):
        for mode in ("short", "flush_and_close"):
            with self.subTest(mode=mode):
                paths = [self.add(f"{i}ά.txt", bytes([i])) for i in range(3)]
                report = self.simulate_full_disk(mode, row=3)
                self.assertEqual((report.renamed_count, report.failed_count, report.remaining_count), (1, 1, 1))
                self.assertEqual(restore_log(self.root, report.log), (1, 1))
                self.assertEqual([p.read_bytes() for p in paths], [bytes([i]) for i in range(3)])

    def test_occupied_rollback_preserves_both_files_and_recovery_mapping(self):
        old = self.add("0ά.txt", b"original")
        untouched = self.add("1ά.txt", b"next")
        report = self.simulate_full_disk("write", before_failure=lambda: old.write_bytes(b"other"))
        self.assertEqual((report.renamed_count, report.failed_count, report.remaining_count), (1, 0, 1))
        self.assertTrue(report.stopped)
        self.assertEqual(report.rows[0].status, "renamed")
        self.assertEqual(old.read_bytes(), b"other")
        self.assertEqual(untouched.read_bytes(), b"next")
        self.assertEqual((self.root / "0a.txt").read_bytes(), b"original")
        pending = report.log.with_suffix(".pending.json")
        self.assertIn(str(pending), report.log_error)
        mapping = json.loads(pending.read_text(encoding="utf-8"))
        self.assertEqual((mapping["original"], mapping["destination"]), ("0ά.txt", "0a.txt"))
        with self.assertRaisesRegex(ValueError, "Unresolved"):
            restore_log(self.root, report.log)

    def test_occupied_parent_skips_unrelated_child(self):
        self.add("Δοκιμή/ά.txt", b"original")
        report = self.apply()
        unrelated = self.add("Δοκιμή/a.txt", b"other")
        self.assertEqual(restore_log(self.root, report.log), (0, 2))
        self.assertEqual(unrelated.read_bytes(), b"other")
        self.assertEqual((self.root / "Dokimi/a.txt").read_bytes(), b"original")

    def test_missing_ancestor_protects_descendants_but_allows_independent_branch(self):
        self.add("Δοκιμή/Ά/ή.txt", b"original")
        neighbor = self.add("Δοκιμή2/ά.txt", b"neighbor")
        report = self.apply()
        (self.root / "Dokimi").rename(self.root / "elsewhere")
        unrelated = self.add("Δοκιμή/A/i.txt", b"other")
        self.assertEqual(restore_log(self.root, report.log), (2, 5))
        self.assertEqual(neighbor.read_bytes(), b"neighbor")
        self.assertEqual(unrelated.read_bytes(), b"other")
        self.assertEqual((self.root / "elsewhere/A/i.txt").read_bytes(), b"original")

    def test_locked_parent_skips_child_even_if_another_folder_appears(self):
        self.add("Δοκιμή/ά.txt", b"original")
        report = self.apply()
        real = engine.rename_no_overwrite

        def locked(src, dst):
            if src.name == "Dokimi":
                self.add("Δοκιμή/a.txt", b"new")
                raise PermissionError("locked")
            return real(src, dst)

        with patch.object(engine, "rename_no_overwrite", locked):
            self.assertEqual(restore_log(self.root, report.log), (0, 2))
        self.assertEqual((self.root / "Δοκιμή/a.txt").read_bytes(), b"new")
        self.assertEqual((self.root / "Dokimi/a.txt").read_bytes(), b"original")

    def test_log_error_on_folder_keeps_earlier_child_undo_usable(self):
        original = self.add("Δοκιμή/ά.txt", b"child")
        report = self.simulate_full_disk("flush", row=3)
        self.assertTrue(report.log_error)
        self.assertEqual((report.renamed_count, report.failed_count), (1, 1))
        self.assertEqual((self.root / "Δοκιμή/a.txt").read_bytes(), b"child")
        self.assertEqual(restore_log(self.root, report.log), (1, 1))
        self.assertEqual(original.read_bytes(), b"child")

    def test_failed_csv_repair_blocks_undo(self):
        original = self.add("ά.txt", b"original")
        with patch.object(engine.os, "truncate", side_effect=PermissionError("read only")):
            report = self.simulate_full_disk("flush")
        self.assertEqual(original.read_bytes(), b"original")
        self.assertTrue(report.stopped and report.log_error)
        self.assertTrue(report.log.with_suffix(".pending.json").is_file())
        with self.assertRaisesRegex(ValueError, "Unresolved"):
            restore_log(self.root, report.log)
