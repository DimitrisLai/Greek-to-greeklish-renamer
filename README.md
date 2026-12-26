# Greek to Greeklish Renamer

**A safe Windows desktop app for converting Greek filenames and folder names to Greeklish.**

[![Download for Windows · 2.5.1 FINAL ZIP](https://img.shields.io/badge/Download_for_Windows-2.5.1_FINAL_ZIP-086862?style=for-the-badge)](https://github.com/DimitrisLai/Greek-to-greeklish-renamer/releases/download/v2.5.1/Greeklish-Renamer-v2.5.1-Windows-Dimitris-Laidis.zip)

[![Windows release](https://github.com/DimitrisLai/Greek-to-greeklish-renamer/actions/workflows/release-v2.5.1.yml/badge.svg)](https://github.com/DimitrisLai/Greek-to-greeklish-renamer/actions/workflows/release-v2.5.1.yml)

[Source ZIP](https://github.com/DimitrisLai/Greek-to-greeklish-renamer/releases/download/v2.5.1/Greeklish-Renamer-v2.5.1-Source-Dimitris-Laidis.zip) · [PDF manual](https://github.com/DimitrisLai/Greek-to-greeklish-renamer/releases/download/v2.5.1/Greek_to_Greeklish_Renamer_User_Manual_v2.5.1_Dimitris_Laidis.pdf) · [SHA-256 checksums](https://github.com/DimitrisLai/Greek-to-greeklish-renamer/releases/download/v2.5.1/SHA256SUMS.txt) · [Release notes](https://github.com/DimitrisLai/Greek-to-greeklish-renamer/releases/tag/v2.5.1) · [Release checks](#release-verification)

![Python 3.10+](https://img.shields.io/badge/Python-3.10%2B-3776AB?logo=python&logoColor=white)
[![MIT License](https://img.shields.io/badge/License-MIT-green)](LICENSE)
[![Python tests](https://github.com/DimitrisLai/Greek-to-greeklish-renamer/actions/workflows/tests.yml/badge.svg)](https://github.com/DimitrisLai/Greek-to-greeklish-renamer/actions/workflows/tests.yml)

**Version 2.5.1 · Created by Dimitris Laidis · MIT License**

## Project status — Feature-complete for 2026

**v2.5.0 is the final planned feature release for 2026.** As of October 23, 2026, no further feature updates or scheduled releases are planned through **December 31, 2026**.

The project remains **public, available to download, and MIT-licensed**. Issues and pull requests can still be submitted, but there is no commitment to a feature roadmap or a regular update schedule. Important security or critical bug fixes, compatibility corrections, or code-signing changes may be published if necessary. Development may be reconsidered in **2027**.

This is a **feature-complete / maintenance-only status**, not an archived or abandoned repository.

## Download

**[Download the Windows ZIP (v2.5.1)](https://github.com/DimitrisLai/Greek-to-greeklish-renamer/releases/download/v2.5.1/Greeklish-Renamer-v2.5.1-Windows-Dimitris-Laidis.zip)**

The **Windows ZIP** contains `GreeklishRenamer.exe` (no Python required), `README_FIRST.txt`, `LICENSE`, and the user manual. **Extract the ZIP before running the EXE.** The Source ZIP includes the GUI, original CLI, tests and documentation. The app runs locally: no accounts, ads, telemetry, uploads or network lookups.

## Verify the official downloads

The release includes `SHA256SUMS.txt` with SHA-256 digests of the Windows ZIP, Source ZIP and PDF. In PowerShell, run:

```powershell
(Get-FileHash .\Greeklish-Renamer-v2.5.1-Windows-Dimitris-Laidis.zip -Algorithm SHA256).Hash
```

Compare the result with the official release `SHA256SUMS.txt`. Hashes confirm file integrity against the published manifest, not independent code-signing trust. Signing is a separate process.

## Undo safety update

Use 2.5.1 for batch renames and for restoring existing logs. If writing the undo log fails, the batch stops immediately. Check the results before closing the window and export them to a working drive if needed. If Undo cannot restore a parent folder, it leaves that folder’s descendants alone and continues with independent branches.

## Release verification

[Windows and Linux tests](https://github.com/DimitrisLai/Greek-to-greeklish-renamer/actions/workflows/tests.yml) · [Release workflow](https://github.com/DimitrisLai/Greek-to-greeklish-renamer/actions/workflows/release-v2.5.1.yml) · [SHA-256 manifest](https://github.com/DimitrisLai/Greek-to-greeklish-renamer/releases/download/v2.5.1/SHA256SUMS.txt)

The suite covers undo log write and flush failures, blocked folder restoration and independent branches. The release workflow also tests the packaged Windows EXE, version metadata, ten-page manual, ZIPs and SHA-256 checksums. The executable is unsigned. Keep an independent backup of important files.

## New in v2.5.0

- **Black theme:** Switch instantly between Light and Black using the appearance button in the title area. This recolors the preview table, checkboxes, controls, history window and results window.
- **Preference saved:** The last selected theme is restored on the next launch. Existing settings automatically default to Light.
- **Zero rename side effects:** Changing appearance never performs a scan, alters checked rows, edits a proposed name, or changes any file or folder.
- **Regression tested:** Theme switching is checked using a real Tkinter GUI under a Linux virtual desktop, plus cross-platform automated tests.

## Previous v2.4.0 improvements

- **Remembered choices:** The last valid folder, chosen file-type preset, and validated custom extension list are stored locally in `settings.json` under `%LOCALAPPDATA%\GreeklishRenamer` (Windows); no filenames or file contents are saved. Missing folders are ignored, and you always choose when to scan.
- **Cancel scan:** During a long preview scan use **Cancel scan** or request cancellation when closing the window. Cancellation is cooperative and safe; it never applies any rename or returns a partial preview. This is separate from **Stop safely**, which stops during an already confirmed rename.
- **Windows 11 modern context-menu status:** A genuine top-level Explorer extension needs a signed sparse/MSIX package and a native `IExplorerCommand` DLL. That deployment is **not part of v2.4.0** while signing/Windows shell tests remain unresolved. The existing **classic Explorer menu** still works via **Show more options**. See [native menu technical requirements](docs/WINDOWS_11_MODERN_MENU.md).

## Windows desktop interface

Use the **Black theme / Light theme** button at the top to choose a dark or light appearance. The choice is remembered locally; this setting only affects the UI.

- **Choose a directory** using Browse, a pasted path or the optional Explorer menu.
- **Extension allow-list:** All, Audio (.mp3/.flac/.wav), MP3, FLAC, WAV or a custom list. While filtering, folder renaming is disabled so unrelated files do not move.
- **Scan progress:** An animated indicator reports folders/files inspected without inventing an incomplete-scan percentage.
- **Explorer menu (classic):** Optional per-user context command, installed or removed from the EXE; Windows 11 may display it under Show more options. Opening only previews; applying still needs confirmation.
- **Windows identity:** Branded icon and EXE version properties; SHA-256 hashes of release assets in `SHA256SUMS.txt`.
- **Include subdirectories** when needed. Off by default.
- Independently choose whether to **rename Greek folder names**. Disabled unless scanning subdirectories.
- **Only rename names with Greek characters**; English-only or existing Greeklish names are skipped.
- **Preview changes** in a table before committing anything.
- **Every preview row has a real checkbox graphic** in the **INCLUDE** column. Click it to include/exclude that individual file or folder. All start checked. A **single button** toggles between **Select None** (when all are checked) and **Select All** (otherwise). You can also press Space on a highlighted row.
- **Edit selected…** or double-click a preview row to correct its new name. File extensions are **protected by default**; an advanced opt-in in the dialog permits changing them deliberately. All custom names are validated for Windows-invalid names and collisions.
- **Find / Show filters** search original or proposed paths and display All, Included, Excluded, or Edited rows. Filtering changes **visibility only** and never changes which items are checked. The Select All/None toggle applies to the entire preview.
- Only checked rows are applied or written to the undo CSV. Unchecked rows remain unchanged. If a selected parent folder contains an unchecked proposed rename, the app blocks applying that combination to avoid changing an excluded item's path.
- The preview CSV records each row's selection and whether its proposed name was manually edited.
- **Export the preview to CSV** without changing files.
- **Apply with confirmation**; reject stale plans when the folder's contents change after Preview.
- **Live progress bar and counter** during Apply: see processed names, percent completed, and successful rename count. The GUI remains responsive while the worker runs.
- **Stop safely** can interrupt a large batch **between** file operations. The app does not exit during an active rename; attempting to close the window offers a safe stop. Completed renames stay recorded in the undo CSV.
- **Detailed results window and CSV** after Apply: renamed, skipped, failed, excluded, and not processed with per-file reasons. A separate `greeklish_result_log_*.csv` is saved automatically next to the undo log; the results window can also export a copy.
- Prevent collisions with numbered suffixes such as `(2)` and `(3)`.
- **History…** lists up to 200 recent undo CSVs saved directly in the selected folder. Select a run to inspect its original and renamed paths (up to 2,000 preview entries) and click **Undo selected run…** to restore after typing `UNDO`. History is read-only until that confirmation; it is not a system-wide database.
- **Atomic no-overwrite moves** prevent replacing an existing destination even if another program creates it between validation and renaming; incompatible filesystems fail safely. Undo uses the same protection.
- **Spreadsheet-safe informational CSV exports** prefix formula-like filenames in preview/results exports. Undo CSVs deliberately preserve exact paths to ensure reliable restoration; treat those logs as data rather than opening unknown logs in spreadsheet applications.
- **Undo from CSV** using the log generated during the rename; require exact `UNDO` confirmation.
- Skip symlinks, junctions and Windows reparse points. Preserve file contents.

### First use

1. Download the [v2.5.1 Windows ZIP](https://github.com/DimitrisLai/Greek-to-greeklish-renamer/releases/tag/v2.5.1) and extract it.
2. Double-click **GreeklishRenamer.exe**.
3. Click **Browse…** and choose a small folder to test.
4. Choose All files or a custom file type, then click **Preview changes**. The scan indicator shows live folder/file counts.
5. Filter the preview to find specific songs, untick any that should stay unchanged, and edit incorrect suggestions. File extensions are protected unless you explicitly opt out. Click **Apply renames** only when satisfied.
6. Watch Apply progress; you can choose **Stop safely** during a long run. Review the detailed results and save both the undo and results CSV logs.

**Before large renames, back up important files independently.** Playlists and programs referencing old paths may need updating. Undo is best-effort if paths were moved or changed after a run.

## Examples

| Original filename | New filename |
|---|---|
| Γιώργος Μαζωνάκης.mp3 | Giorgos Mazonakis.mp3 |
| Δημήτρης Κόκοτας.flac | Dimitris Kokotas.flac |
| DJ Set - Ελληνικά.mp3 | DJ Set - Ellinika.mp3 |
| English Song.mp3 | *(unchanged)* |

Transcription uses simplified **ELOT 743 / ISO 843-inspired ASCII** rules, not fully compliant or certified romanization. Familiar spellings of personal names can vary.

## Python source version

Requires Python 3.10+ and the standard library (including Tkinter); no `pip install` is needed to run the application.

```powershell
py greeklish_gui.py                 # Launch the desktop interface
py greeklish_gui.py --self-test     # Noninteractive filesystem smoke test
py rename_greek_to_greeklish.py     # Original interactive CLI
py rename_greek_to_greeklish.py --path "D:\Music" --no-recursive --dry-run
py rename_greek_to_greeklish.py --path "D:\Music" --recursive --files-only
py rename_greek_to_greeklish.py --path "D:\Music" --undo "D:\Music\greeklish_rename_log_...csv"
```

The original `Run_Greek_to_Greeklish.cmd` remains for console users. `Run_Greeklish_Renamer_UI.cmd` launches the GUI from the source edition.

### Explorer integration (optional)

Extract the release ZIP to a **permanent folder** and open `GreeklishRenamer.exe`. Click **Explorer menu…** and select **Yes** to install/update, **No** to remove or **Cancel** to keep it unchanged. No administrator privileges are needed; the tool writes only to the current user's Explorer settings. The right-click command **Convert to Greeklish (preview)** only opens a read-only preview. On Windows 11 it may appear under **Show more options**. If you move the executable, reinstall the menu or remove it before deletion.

You can also open `py greeklish_gui.py --folder "D:\Music"` from source, without any registry changes.

## Testing

```powershell
py -m unittest discover -s tests -v
```

GitHub Actions runs regression tests on **Windows and Linux** using **Python 3.10 and 3.13**. The release workflow builds a Windows EXE using PyInstaller and runs a noninteractive EXE smoke test. A person should still test opening the GUI and renaming a small folder on an actual Windows desktop.

## Documentation and support

- [PDF User Manual — v2.5.1](https://github.com/DimitrisLai/Greek-to-greeklish-renamer/releases/tag/v2.5.1) (included with the Windows ZIP)
- [Changelog](CHANGELOG.md) · [Contributing](CONTRIBUTING.md) · [Security](SECURITY.md) · [MIT License](LICENSE)
- [Report an issue](https://github.com/DimitrisLai/Greek-to-greeklish-renamer/issues) using fictional filenames and nonsensitive paths

Copyright © 2026 **Dimitris Laidis**. Licensed under the MIT License. Source: [GitHub](https://github.com/DimitrisLai/Greek-to-greeklish-renamer).
