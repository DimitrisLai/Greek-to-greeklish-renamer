# Greek to Greeklish Renamer v2.5.1 — Undo safety update

Use this maintenance release before your next batch rename or Undo. Existing two-column undo CSVs remain supported.

### Two fixes

- **Undo log failure.** A write or flush failure could previously let renames continue without a usable record. The app now stops at the first logging error, attempts to put the last item back without overwriting another file, and reports what actually changed. Earlier completed rows are preserved.
- **Occupied parent folder.** If the original folder name has been reused, an older version could rename unrelated files inside the replacement folder. Undo now skips the whole affected branch when a parent cannot be restored. Other branches can still be restored.

### If the app stops

Read the error and export the results to a working drive before closing. Keep any `.pending.json` beside the CSV. This recovery record contains the last attempted mapping. Check the original and destination on a separate copy before manual recovery. Undo is blocked while the recovery record remains. Do not force Undo by deleting the record.

The update cannot reconstruct names absent from older logs. Keep independent backups. Tests cover failed writes and flushes, a blocked rollback, nested folder conflicts and unchanged unrelated content.

### Downloads

- `Greeklish-Renamer-v2.5.1-Windows-Dimitris-Laidis.zip` — standalone Windows EXE, guide and license.
- `Greeklish-Renamer-v2.5.1-Source-Dimitris-Laidis.zip` — source code and automated tests.
- `Greek_to_Greeklish_Renamer_User_Manual_v2.5.1_Dimitris_Laidis.pdf` — printable user manual.
- `SHA256SUMS.txt` — SHA-256 hashes.

### Known limitation

On Windows 11 the optional Explorer integration still uses the classic right-click menu under **Show more options**. A modern top-level extension is not included.

**Code signing:** The EXE is currently **unsigned**. Verify official GitHub release files and SHA-256 checksums, and do not bypass Windows security warnings.

Repository: https://github.com/DimitrisLai/Greek-to-greeklish-renamer
