---
id: 77644a0a-2c3e-4940-a1ce-3f31352c0c3c
title: "PixelBoard (GitHub clone)"
type: project
summary: "Akshay Kadam's open-source Gboard mod (PixelBoard) cloned to E:\\It-Project\\PixelBoard on 2026-12-04, git history removed; rebranded to Parth on 2026-12-04; not built yet."
state: doing
owner: Parth Shingala
area: me
completion: "The project builds output/PixelBoard.apk on this PC, or Parth says what he wants to do with it."
status: active
created: "2026-12-04"
updated: "2026-12-04"
visibility: private
---
Up: [[40-Action/projects/Projects|Projects]]

# PixelBoard (GitHub clone)

**Done when:** the project builds `output/PixelBoard.apk` on this PC, or Parth says what he wants to do with it.

## Where it lives
- Source: https://github.com/Akshayykadam/PixelBoard (public, GPL-3.0, by Akshay Kadam). Not Parth's code.
- Local copy: `E:\It-Project\PixelBoard` (about 65 MB). Cloned 2026-12-04 at commit `8817395` (2026-12-02, 97 commits). The `.git` folder was removed on Parth's instruction, so this copy has no git history and no link to GitHub (artifact-verified).
- Rule (owner-confirmed 2026-12-04): every repo Parth gives goes in `E:\It-Project\<repo name>`, with its details saved here in the brain.

## What it is (from the repo README, reported)
- A modded Google Gboard keyboard for Android 10–17 (arm64, no root). Installs next to the normal Gboard as `com.akshaykadam.pixelboard`.
- Adds Pixel features: "Rambler" natural voice typing, AI writing tools (proofread, tone rewrite), longer clipboard history, rounded keys, camera text scan, an in-app updater.
- Latest release: v1.3.8. A ready APK is on the GitHub releases page; Parth did not ask to download it.

## How the code is built (artifact-verified by reading the files)
- `pixelboard-patches/`: the patch source in Kotlin (`patches/`) and Java (`extensions/`), with Gradle. Recompiling it (`./build.sh -r`) needs GitHub Packages login details (`gpr.user`, `gpr.key` in `gradle.properties`).
- `patches/PixelBoard.mpp`: the ready patch bundle (1.2 MB), plus older versions 1.2.0–1.3.8.
- `tools/patcher.jar` (44 MB): applies the patches to a stock Gboard APK and signs it. `tools/sanitize_apk_resources.py` cleans the result.
- `build.sh` (bash): takes `input/gboard.apk`, runs the patcher with `options.json`, writes `output/PixelBoard.apk`.
- Version note: the README says Gboard **18.6.3.100** only, but `build.sh` and the last commit also use **18.6.10** (`input/gboard-18.6.10-merged.apk`); `output/patching-result.json` shows a successful 18.6.10 build. Which one to use is not settled.

## Set-up status on this PC (2026-12-04)
- Done: cloned, `.git` removed, files read.
- **Not built.** Missing on this PC:
  1. **Java 21** (`java` not found).
  2. **Stock Gboard APK** in `input/` (about 122 MB, from APKMirror). A third-party download, so it needs Parth's OK.
  3. `build.sh` looks for Java in macOS paths; on Windows, run it in Git Bash with `JAVA_HOME` set to Java 21.
- Python is installed (needed by `build.sh`). ADB is at `D:\App data\platform-tools\adb.exe` if Parth wants to install the APK on a phone.


## Rebrand and cleanup (2026-12-04, artifact-verified by reading the files)
Parth asked to remove the past owner's name everywhere, put his name instead, and remove unneeded files.
- **Renamed:** code package `com.akshaykadam.pixelboard` → `com.shingalaparth.pixelboard` (folders and about 1,700 mentions in 292 files); author fields, app credit footer, update checker and download links now say Parth Shingala / `shingalaparth/PixelBoard`. That GitHub repo does not exist yet, so the in-app update check will find nothing until Parth makes it.
- **Removed (65 MB → 47 MB):** IDE copies of the code (`patches/bin`, 113 files), 10 old patch versions, duplicate JSON files, `.vscode`, `RELEASE_NOTES.md`, an old build report, the screenshot image (it showed the old author's name), the old author's signing keys (`tools/morphe-data`, not used by `build.sh`; a new key is made on first build) and the second README.
- **Kept on purpose (GPL-3.0 rule, interpretation):** the old names stay only in `LICENSE` (copyright lines, with Parth's line added), a new `NOTICE.md`, one credit line in `README.md` and one source comment in `GboardPatchRegistry.kt`. The license requires these notices to stay in any shared copy.
- **Not done yet:** the ready bundle `patches/PixelBoard.mpp` was compiled by the old author and still has the old names inside. Parth's names reach the APK only after rebuilding from source (`./build.sh --rebuild`), which needs Java 21, the Android SDK and a GitHub token with `read:packages`. Nothing was compiled, so the rename is checked by text only (package lines match folders; scripts and JSON parse).

## Technology (interpretation, from the code)
Android app patching ("ReVanced/Morphe" style): Kotlin patch code changes Gboard's compiled code (smali/dex) and resources; a Java "extension" adds new screens (settings, updater, Rambler voice); Gradle builds a `.mpp` bundle; `patcher.jar` applies it to the stock Gboard APK and signs it.

## Tasks
Tasks with `project` = this note show on the business page and in the Tasks table.
