---
name: pc-cleanup
description: Free up space on Parth's Windows PC (the C drive) and tune it safely - scan what is using space, clear caches that regenerate, run admin steps (Windows temp, Update cache, DISM, pagefile), with a keep-list and a dry run before anything is deleted. Use when Parth says "clean up my PC", "free up C drive", "C is full", "clear cache", "what can I delete", "deep scan C", "free space", "pagefile", "PC is slow" or "memory or RAM cleanup".
---

# PC cleanup (Parth's Windows PC)

**Machine:** HP 15s laptop, Windows 11, 8 GB RAM (2 x 4 GB DDR4 SODIMM), one 512 GB SSD split into C:, D: and E:. C: is 182.5 GB and is the drive that fills up. Facts: memory `parth-pc-8gb-ram-laptop`. Keep-list: memory `c-drive-cleanup-keep-list`.

## The rule for every run
1. **Scan first.** Read-only. Changes nothing.
2. **Show the dry-run list** (sizes, what each item is, which app must be closed). Say what is kept.
3. **Wait for Parth's yes.** Tier 1 can be approved as one group. Every Tier 3 item needs its own yes.
4. **Apply** the approved tier only.
5. **Scan again and check the keep-list.** Report the before and after free space.
6. **Log it** in the brain (`python 90-System/tools/add.py log "..."`) and update the keep-list memory when the keep-list changes.

**Never:** delete anything not listed in `scripts\targets.ps1`; touch the keep-list; use `rm -rf` on user folders; delete the `claude` folder in `Temp` (live session scratchpads); use RAM "cleaner" apps (they make RAM worse). Close the named app first; the scripts skip any group whose app is running.

## Files (all in `scripts\`, run with PowerShell)
| File | What it does | Changes files? |
|---|---|---|
| `targets.ps1` | The lists: Tier 1 groups, keep-list patterns, Tier 2 step names. Edit here when a new cache is found. | no |
| `scan-c.ps1` | Free space, Tier 1 sizes, keep-list check, Tier 2 status. About 1-2 min. | no |
| `clean-tier1.ps1` | Tier 1 caches. **Dry run by default.** `-Apply` deletes. `-Only "Chrome"` runs one group. | only with `-Apply` |
| `admin-tier2.ps1` | Admin steps. **Dry run by default.** `-Apply` needs an elevated PowerShell. `-Steps` picks steps. | only with `-Apply` |
| `scan-tree.ps1` + `scan-tree.cs` | Full size map of C: (or `-Root 'C:\Users\parth\.cache'`). Writes the biggest folders and files over 300 MB. About 2-3 min on C:. | no |

Logs go to `%USERPROFILE%\pc-cleanup-logs\`.

Dry run (safe, run it first):
```powershell
powershell -NoProfile -ExecutionPolicy Bypass -File "E:\Business\Brains\Parth_Brain\.claude\skills\pc-cleanup\scripts\scan-c.ps1"
```
```powershell
powershell -NoProfile -ExecutionPolicy Bypass -File "E:\Business\Brains\Parth_Brain\.claude\skills\pc-cleanup\scripts\clean-tier1.ps1"
```
Apply (only after Parth's yes):
```powershell
powershell -NoProfile -ExecutionPolicy Bypass -File "E:\Business\Brains\Parth_Brain\.claude\skills\pc-cleanup\scripts\clean-tier1.ps1" -Apply
```

## Tier 1: safe caches (regenerate on their own; dry run, then yes)
| Group | What is removed | Close first | Comes back? |
|---|---|---|---|
| CapCut cache | `AppData\Local\CapCut\User Data\` `Cache`, `LVOPTmp`, `Crash`, `Log`. Drafts, Projects, Presets, Config, Resources, Download and EMaterial are never touched. | CapCut | yes |
| HyperFrames extract cache | `AppData\Local\Temp\hyperframes-extract-cache-u` | HyperFrames render | yes |
| Chrome AI model | `Google\Chrome\User Data\OptGuideOnDeviceModel` (about 4 GB, Gemini Nano). Chrome downloads it again unless `chrome://flags` "Optimization Guide On Device Model" is disabled. | Chrome | yes, unless the flag is off |
| Chrome component caches | `component_crx_cache`, `optimization_guide_model_store`, `SODALanguagePacks`, `SODA`, `screen_ai`, `WasmTtsEngine` | Chrome | yes |
| Chrome profile caches | In all 11 profiles (`Default`, `Profile N`): only `Cache`, `Code Cache`, `GPUCache`. Bookmarks, Login Data, Cookies and Preferences are never touched. | Chrome | yes |
| VS Code caches | `AppData\Roaming\Code\` `CachedExtensionVSIXs`, `CachedData`, `Cache`, `Crashpad` | VS Code | yes |
| Office caches | `AppData\Local\Microsoft\Office\16.0\` `WEF`, `WebServiceCache`, `SmartLookupCache`, `ResourceInfoCache`, `BackstageInAppNavCache`, `PersistentMapCache`. `OfficeFileCache` is not touched (it can hold offline copies). | Word, Excel, PowerPoint, Outlook | yes |
| Wispr Flow old versions | Older `app-*` folders and older `packages\*.nupkg`. The newest of each is kept. | Wispr Flow | no (old versions only) |
| Leftover updater folders | `AppData\Local\canva-updater`, `obsidian-updater`, `antigravity-updater`, `@zcodedesktop-updater`, `@opencode-aidesktop-updater` | none | the apps download again |
| Canva cache | `AppData\Roaming\Canva\Cache`, `Code Cache` | Canva | yes |
| Electron caches | `AppData\Local\electron`, `electron-builder\Cache` | none | yes |
| pnpm store | `AppData\Local\pnpm` and Codex's `Packages\OpenAI.Codex_2p2nqsd0c76g0\LocalCache\Local\pnpm` | none | on the next install |
| Playwright browsers | `AppData\Local\ms-playwright`, `ms-playwright-go` | none | run `playwright install` again |
| Codex npm cache | `...LocalCache\Local\npm-cache` (if present) | none | yes |
| Old Codex runtimes | `.cache\codex-runtimes\codex-primary-runtime.previous-*` | none | no need |
| rembg models | `.rembg\models` | none | when a background removal runs again |
| Gradle caches | `.gradle\caches`, `.gradle\wrapper` | none | the next Vboard build downloads them again (5-10 min, needs internet). See memory `vboard-build-recipe`. |
| HyperFrames history | `.cache\hyperframes\history\<id>` folders older than 2 days (rollback copies only) | HyperFrames | no |
| Crash dumps, Edge leftovers | `AppData\Local\CrashDumps`, Edge `ProvenanceData`, Edge `Crashpad` | Edge | yes |
| User temp | Files in `AppData\Local\Temp` older than 1 day, except the `claude` folder | none | yes |

Not a Tier 1 item, but known: the **uv cache** is hard-linked into venvs, so deleting it frees 0 GB. Do not propose it.

## Tier 2: admin steps (elevated PowerShell)
| Step | What it does |
|---|---|
| `windows-temp` | Empties `C:\Windows\Temp` |
| `google-updater` | Empties `C:\Program Files (x86)\Google\GoogleUpdater\crx_cache` |
| `mongo-log` | Clears `C:\Program Files\MongoDB\Server\8.0\log\mongod.log` (skipped while mongod runs) |
| `windows-update-cache` | Stops `wuauserv`, empties `C:\Windows\SoftwareDistribution\Download`, starts `wuauserv` again |
| `dism-component` | `DISM /Online /Cleanup-Image /StartComponentCleanup`. No `/ResetBase`, so Windows updates can still be uninstalled. Takes minutes. |
| `pagefile` | Automatic management off; 4096 MB start, 12288 MB max. **Applies after a reboot**, then check that it stuck. |

Dry run (no admin needed):
```powershell
powershell -NoProfile -ExecutionPolicy Bypass -File "E:\Business\Brains\Parth_Brain\.claude\skills\pc-cleanup\scripts\admin-tier2.ps1"
```
Apply, elevated (Windows asks for admin; read the log file, the window closes by itself):
```powershell
Start-Process -FilePath "$env:SystemRoot\System32\WindowsPowerShell\v1.0\powershell.exe" -Verb RunAs -Wait -ArgumentList '-NoProfile -ExecutionPolicy Bypass -File "E:\Business\Brains\Parth_Brain\.claude\skills\pc-cleanup\scripts\admin-tier2.ps1" -Apply'
```
Only Parth can approve the admin prompt; never click it or confirm it for him. Run a single step with `-Steps pagefile`, for example, by adding that to the ArgumentList.

## Tier 3: ask Parth for each item; never automatic
Sizes from the scan on 2026-12-17 unless marked 2026-12-11 (re-measure with `scan-tree.ps1` before deciding):
- **Snipping Tool screen recordings**, 4.8 GB on 2026-12-17 (`AppData\Local\Packages\Microsoft.ScreenSketch_...\TempState\Recordings`). One 4.77 GB recording from 2026-12-16. It is Parth's own file: ask before deleting, it may hold business content.
- **Claude session scratchpads**, `AppData\Local\Temp\claude`, 3.8 GB. Each session has its own folder. Only folders of sessions that are finished may go; ask first and name the sessions.
- **Office update download packages**, `Program Files\Microsoft Office\Updates\Download`, about 1.0 GB (2026-12-17). Leftover from updates; Windows Admin rights needed.
- **Edge old version folder** `Program Files (x86)\Microsoft\Edge\Application\158.0.4370.61` (plus the matching EdgeCore folder). The 159 version is current. Leave it to Edge's own cleanup unless Parth asks.
- **Claude desktop VM disk**, 8.4 GB on 2026-12-17 (8.9 GB on 2026-12-11). Claude must be closed.
- **Claude and Codex chat history**: `.claude\projects` 4.1 GB, `.codex` 3.8 GB (includes `thread_history_1.sqlite`, 0.77 GB).
- **Python 3.12 user packages**, 3.6 GB (torch, 2026-12-11). Projects that import them break.
- **Brave browser**, about 1.1 GB in its current version folder (new since 2026-12-11; about 1.7 GB in total on 2026-12-11). Uninstall it if Parth does not use it.
- **GitHub Desktop**, about 1.1 GB (2026-12-11; uninstall).
- **WSL leftover disk** `Program Files\WSL\system.vhd`, 0.38 GB. Check `wsl -l` first: no distribution means it can go.
- **Old Antigravity IDE** `AppData\Local\Programs\Antigravity IDE` (about 0.35 GB of uninstall data), `n8n` and Adobe leftovers (not measured yet).
- **DISM `/ResetBase`**, about 1-2 GB. It stops Windows from uninstalling current updates.

Already done 2026-12-11 (not to be repeated): Docker Desktop uninstalled; Rust uninstalled (`rustup self uninstall`).

## Keep-list (never delete)
Parth's final call, 2026-12-11. Checked by `scan-c.ps1` on every run:
- **All Chrome profiles** (11 of them): bookmarks, logins, cookies, preferences.
- **Zoom** (`AppData\Local\Zoom`, `AppData\Roaming\Zoom`).
- **Slack:** not installed on this PC when checked on 2026-12-17. Keep it if it is installed later.
- **/watch skill:** `%USERPROFILE%\.cache\watch` (whisperx-venv and the Whisper large-v3 model) and the brain's `.claude\skills\watch`.
- **CapCut 3.9.0 installer:** `%USERPROFILE%\Downloads\capcut-3-9-0-1459.exe`. CapCut user data (Projects, Presets, Config, Resources).
- **HyperFrames render parts:** `.cache\hyperframes\` `chrome`, `tts`, `optional`, `background-removal`, `fonts`.
- **Personal files:** Downloads, Documents, Desktop, Pictures, Videos, OneDrive.

Parth's rule for everything else: judge by what he uses with Claude, and ask when unsure.

## Verify after every apply
1. Run `scan-c.ps1`. Free space should be higher by about the amount the log reports.
2. Keep-list lines all say OK, and Chrome shows 11 profiles with data.
3. If a group says "still locked", close that app and run the same command again.
4. Tier 2 `pagefile`: check the pagefile after a reboot (`scan-c.ps1` prints it). It was found automatic again on 2026-12-17.

## Facts about this PC (so the next run does not repeat the work)
- RAM: Phone Link off, transparency and animation effects off, and SysMain disabled were done on 2026-12-11. The real fix is 2 x 8 GB RAM (not done; the board allows 32 GB).
- The 8 GB RAM limit makes big renders and many apps slow. Plan renders around it (see memory `render-1080p-not-4k`).
- **History:** round 1 (2026-12-11) C: free 17.7 to 46.6 GB. Round 2 after a reboot: 57 to 67.3 GB. Details in memory `c-drive-cleanup-keep-list`.
- **2026-12-17 check:** C: free 43-45 GB (down about 22 GB from 67.3). Biggest growth since 12-11, from `scan-tree.ps1`: Snipping Tool recording 4.8 GB; Chrome AI model back (3.98 GB, Tier 1); Edge 159 installed with the 158 folder kept (about 3 GB across the Edge folders); Brave's current version folder (1.1 GB); Office update packages (1.0 GB); two new Wispr Flow `app-*` folders (1.3 GB; Tier 1 removes the older one, 0.66 GB); Claude session scratchpads (3.8 GB); Claude and Codex history; pagefile 14.3 GB.
- **Pagefile:** on 2026-12-17 it was automatic again (14.3 GB on C:). The fixed 4096/12288 setting from 2026-12-11 did not stick. Re-apply with Tier 2 `pagefile` and reboot, then check.
- **Slack:** not installed on this PC (checked 2026-12-17). Zoom is installed.
- **Tier 1 at the 2026-12-17 dry run:** about 11.4 GB listed in total. About 4.2 GB can go while Chrome, Wispr Flow, VS Code and Edge are closed. The rest is held until they close.
