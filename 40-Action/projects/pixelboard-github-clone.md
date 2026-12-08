---
id: 77644a0a-2c3e-4940-a1ce-3f31352c0c3c
title: "Vboard (modified from PixelBoard)"
type: project
summary: "Vboard: my renamed and cleaned fork of the PixelBoard Gboard mod; built from source on 2026-12-05 (APK not installed yet) and published as a public source-only repo shingalaparth/Vboard."
state: doing
owner: Parth Shingala
area: me
completion: "Vboard APK installed and tested on Parth phone, or Parth decides to stop using it."
status: active
created: "2026-12-04"
updated: "2026-12-05"
visibility: private
---
Up: [[40-Action/projects/Projects|Projects]]

# Vboard (modified from PixelBoard)

**Done when:** the Vboard APK is installed and tested on Parth's phone, or Parth decides to stop using it.

## Status 2026-12-05 (newer than the sections below; those stay as history)
- **Renamed to Vboard** (owner-confirmed 2026-12-05, because "Pixel" is Google's trademark). Package `com.shingalaparth.vboard`, folder `E:\It-Project\Vboard`, about 240 files changed; the old authors' names remain only in `LICENSE`/`NOTICE.md` and one README line, as the GPL requires.
- **Built from source** (measured 2026-12-05): Gradle build successful in 37 minutes, 4 patches applied to the official Gboard 18.6.3.1002251336 (arm64 bundle from APKMirror, signer checked equal to the Google-signed Gboard on Parth's phone). Output `output/Vboard.apk`, 127,794,138 bytes, sha256 `fd1eb7b3...90be1`, signed with a new local key (`CN=Vboard`). Checked in the APK: package, no "install apps" permission (updater switched off), zero old-name strings, no web hosts beyond Google, GitHub and Tenor.
- **Tools verified:** `patcher.jar` equals the official Morphe v1.16.0 release hash; APKEditor 1.4.9 and Temurin JDK 21.0.13 hashes match their publishers. Java lives in `D:\App data\jdk21`.
- **Fixes made for Windows:** `tools/sanitize_apk_resources.py` now finds `zipalign.exe`/`apksigner.bat`, reads tool output as UTF-8 and waits up to 3 minutes for aapt2; run the build with `PYTHONUTF8=1`.
- **Live repo:** https://github.com/shingalaparth/Vboard, **public**, source only (316 files, commit `5c95b84`, GPL-3.0, noreply commit email). Verified on GitHub: no APK, Gboard file, key, patcher.jar or patch bundle in it. Parth chose public on 2026-12-05 after being told it may breach Google's terms.
- **Installed on Parth's phone 2026-12-05 14:24** over USB (measured: package `com.shingalaparth.vboard` present, signer is the new Vboard key, no dangerous permission granted yet, default keyboard still the old author's `com.akshaykadam.pixelboard`). **Not done:** Vboard is not enabled or tried as a keyboard yet; the old author's app is still installed.
- **Build inputs are not in git:** `input/gboard.apkm`, `tools/patcher.jar`, `tools/APKEditor.jar`, `patches/Vboard.mpp`, `tools/patcher-data/` (the key). A token with `read:packages` is needed to compile the patches (Parth granted it on his GitHub login 2026-12-05).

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

## How the AI features work (artifact-verified by reading the code, 2026-12-05; not run)
- **PixelBoard has no AI of its own:** no model, no API key, no server. It switches on Google's AI that is already hidden inside Gboard. The only network code of its own I found is the update check to GitHub (reported by reading; not traced at runtime).
- **The trick:** Google keeps features behind server-sent flags (switches). A renamed app gets no server config, so they stay off. The Kotlin patches rewrite Gboard so every flag check calls PixelBoard's Java runtime (`GboardAiWritingToolsRuntime.applyOverriddenFlagValue`), which answers "on" for about 100 listed flags (writing tools, voice commands, spell chips, emoji, OCR scan). It also supplies the config Google's server would send (`extension/phenotype/`).
- **AI Writing Tools** (proofread, tone rewrite, "describe your edit", voice edit commands): Google's Gemini. Default backend `GBOARD_SERVER` sends the text to Google's server (the app's own screen says so). `PRIVATE_INFERENCE_AICORE` / `ASTREA` run on the phone (Gemini Nano) and only unlock on Pixel 8 Pro, Pixel 9 and Pixel 10 (a device list in `GboardAiWritingToolsDeviceSupport`). PixelBoard also raises the input word limit, forces the production server target and adds voice-command languages (de, es, fr, it, ja).
- **Rambler / advanced voice typing:** Google's Gemini dictation. PixelBoard turns the flags on, lets you pick the `advanced` or `rambler` backend, checks Google Speech Services (`com.google.android.tts`) is installed, and stops the endless offline language-pack download loop.
- **What PixelBoard fixes in Rambler:** injects a verbatim and custom-instruction block into the session's `user_preferences`, so dictation keeps your exact words; stops repeated phrases being dropped and similar text being overwritten; keeps real voice commands ("make it all caps", "translate to...", "undo"); keeps dictation alive across screen rotation.
- **Fragile:** the patches target scrambled class names of one Gboard version (for example `Lifn;`, `Lrzb;`), so every Gboard update can break them. Whether Google's servers keep accepting the renamed app is not verified.

## Security check (artifact-verified by reading source and the bundle, 2026-12-05; nothing was run or tested)
- **Source (about 400 files): no malware patterns found.** No upload of typed text, no hidden servers, no remote code loading, no shell commands, no stored keys or passwords. The only network code is the update check to GitHub and an APK download through Android's DownloadManager; the user taps install.
- **Permissions it adds:** camera (text scan), read images and storage (screenshot chips), install packages (updater). The keyboard itself sees everything typed.
- **Risks, not malware:** the signature-bypass patch turns off a Gboard protection on purpose; the updater has no hash check and trusts whoever owns the release repo (Android still refuses an update signed with a different key); `build.sh` signs with the fixed password `pixelboard`; the settings screen is exported.
- **Could not verify:** `tools/patcher.jar` (the public Morphe 1.16.0 patcher, sha256 `82a0df2f...6806c`, not rebuilt); `patches/PixelBoard.mpp` (the old author's compiled bundle: only github.com links inside, but not proven equal to the source; its updater still points at the old author's repo); the stock Gboard APK and the author's prebuilt APK (not downloaded).
- **Safe way to use:** build from this source with `./build.sh --rebuild`, never install a prebuilt APK from anyone, and try it on a spare phone or emulator before a phone with banking apps.

## Phone scan (measured over USB debugging, read-only, 2026-12-05)
- **Installed app:** `com.akshaykadam.pixelboard`, version 18.6.3.1002251336, installed 2026-12-03 by tapping an APK (Google package installer). So it is the **old author's prebuilt APK**, not a build from this cloned source. It is the **default keyboard**. File sha256 `19a7fb35...c916d`; signed with a self-made key (`CN=PixelBoard`, valid to 2054), so its maker cannot be checked.
- **Its permissions:** microphone granted (voice typing); camera, images, contacts, accounts denied; "install apps" not granted. Not installed in the clone space.
- **Its network use (Android counters, period since the stats were last reset):** received about 82 MB over Wi-Fi and 0.26 MB mobile; sent about 2.5 MB over Wi-Fi and 0.33 MB mobile. This fits Gboard downloading language packs; the content of the traffic is not visible.
- **Inside the APK:** web addresses found are Google, GitHub (old author's repo for updates), Tenor GIFs and standard schema sites. A string scan does not prove there is nothing else.
- **Phone-wide, fine:** no accessibility services, no device admins, only Google notification listeners, bootloader locked, verified boot green, storage encrypted, release-keys build, Play Protect check on.
- **Phone-wide, risks:** Android security patch is 2025-03-01 (about 21 months old); USB debugging and developer options are on; 7 apps may install other apps (including Chrome, WhatsApp, Telegram); 5 sideloaded ReVanced-type apps, including a ReVanced Manager from the unofficial site revanced.net (`com.revanced.net.revancedmanager`) that can install apps.
- **Not checked:** the other Play Store apps one by one, phone firmware, and no antivirus engine or online hash lookup was used.

## Technology (interpretation, from the code)
Android app patching ("ReVanced/Morphe" style): Kotlin patch code changes Gboard's compiled code (smali/dex) and resources; a Java "extension" adds new screens (settings, updater, Rambler voice); Gradle builds a `.mpp` bundle; `patcher.jar` applies it to the stock Gboard APK and signs it.

## Tasks
Tasks with `project` = this note show on the business page and in the Tasks table.
