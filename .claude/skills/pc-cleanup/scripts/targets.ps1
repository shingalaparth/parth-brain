# pc-cleanup shared targets. Dot-sourced by scan-c.ps1, clean-tier1.ps1 and admin-tier2.ps1.
# Parth's PC: HP 15s laptop, Windows 11, user parth. C: is the drive that fills up.
# Every path below was seen on this PC (dirs.tsv scan 2026-12-11 or the cleanup logs, or a live listing 2026-12-17).
# Anything not listed here is NOT touched by the scripts.

$H = $env:USERPROFILE
$L = $env:LOCALAPPDATA
$R = $env:APPDATA
$Pkg = "$L\Packages\OpenAI.Codex_2p2nqsd0c76g0\LocalCache\Local"

# Never delete a path matching one of these (regex on the full path). Keep-list: Parth's final call 2026-12-11.
$Protected = @(
  'Google\\Chrome\\User Data\\(Default|Profile \d+|Guest Profile|System Profile)\\(?!Cache$|Code Cache$|GPUCache$)',   # Chrome profile data: bookmarks, logins, cookies
  'Google\\Chrome\\User Data\\Local State',
  '\\Slack\\', '\\Zoom\\', 'Zoom\\',                # Slack and Zoom: apps and caches stay
  '\\\.cache\\watch\\',                             # /watch skill: whisperx-venv and Whisper models
  'large-v3',
  'capcut-3-9-0',                                  # old CapCut 3.9.0 installer (Downloads)
  'CapCut\\(Projects|Presets|Config|Resources|Download|EMaterial)',
  'WisprFlow\\(flow\.sqlite|logs)',
  '\\\.cache\\hyperframes\\(chrome|tts|optional|background-removal|fonts)',   # HyperFrames render needs these
  '\\Downloads\\', '\\Documents\\', '\\Desktop\\', '\\Pictures\\', '\\Videos\\', '\\OneDrive\\',
  '\\\.ssh\\', '\\\.aws\\', '\\\.gemini\\', '\\CapCut\\capcut_agent\\'
)

function Test-Protected([string]$Path) {
  foreach ($rx in $Protected) { if ($Path -match $rx) { return $true } }
  return $false
}

# Size in GB of a file or folder (0 if missing). Counts every file recursively, skipping ones we cannot read.
function Get-SizeGB([string]$Path) {
  if (-not (Test-Path -LiteralPath $Path)) { return 0 }
  $item = Get-Item -LiteralPath $Path -Force -ErrorAction SilentlyContinue
  if ($null -eq $item) { return 0 }
  if (-not $item.PSIsContainer) { return [math]::Round($item.Length / 1GB, 2) }
  $sum = [int64]0
  try {
    Get-ChildItem -LiteralPath $Path -Recurse -Force -File -ErrorAction SilentlyContinue | ForEach-Object { $sum += $_.Length }
  } catch {
    # some folders throw on a broken link or a locked subfolder; keep what was counted
  }
  return [math]::Round($sum / 1GB, 2)
}

# Tier 1: caches and leftovers that the app or Windows re-creates on its own.
# App = a process name pattern to close first ('' = none). Each path is removed whole (the folder itself), except where noted.
function Get-Tier1 {
  $chromeCaches = @()
  $chromeUD = "$L\Google\Chrome\User Data"
  if (Test-Path -LiteralPath $chromeUD) {
    Get-ChildItem -LiteralPath $chromeUD -Directory -Force | Where-Object { $_.Name -match '^(Default|Profile \d+)$' } | ForEach-Object {
      foreach ($c in 'Cache', 'Code Cache', 'GPUCache') { $chromeCaches += (Join-Path $_.FullName $c) }
    }
  }

  # Wispr Flow: keep the newest app-* folder and the newest package; the older ones go.
  $wispr = @()
  if (Test-Path -LiteralPath "$L\WisprFlow") {
    $apps = @(Get-ChildItem -LiteralPath "$L\WisprFlow" -Directory -Filter 'app-*' -Force | Sort-Object Name)
    if ($apps.Count -gt 1) { $wispr += @($apps | Select-Object -SkipLast 1 | ForEach-Object { $_.FullName }) }
    $pk = @(Get-ChildItem -LiteralPath "$L\WisprFlow\packages" -File -Filter '*.nupkg' -Force -ErrorAction SilentlyContinue | Sort-Object Name)
    if ($pk.Count -gt 1) { $wispr += @($pk | Select-Object -SkipLast 1 | ForEach-Object { $_.FullName }) }
  }

  # Codex runtimes left behind by updates (*.previous-*).
  $oldCodex = @()
  if (Test-Path -LiteralPath "$H\.cache\codex-runtimes") {
    $oldCodex = @(Get-ChildItem -LiteralPath "$H\.cache\codex-runtimes" -Directory -Filter '*.previous-*' -Force | ForEach-Object { $_.FullName })
  }

  # HyperFrames render history: rollback copies. Keep the last 2 days, remove the older folders.
  $hfOld = @()
  if (Test-Path -LiteralPath "$H\.cache\hyperframes\history") {
    $hfOld = @(Get-ChildItem -LiteralPath "$H\.cache\hyperframes\history" -Directory -Force | Where-Object { $_.LastWriteTime -lt (Get-Date).AddDays(-2) } | ForEach-Object { $_.FullName })
  }

  # User temp older than 1 day. Never the 'claude' folder (live session scratchpads).
  $tempOld = @()
  if (Test-Path -LiteralPath "$L\Temp") {
    $tempOld = @(Get-ChildItem -LiteralPath "$L\Temp" -Force | Where-Object { $_.Name -ne 'claude' -and $_.Name -notlike 'hyperframes-extract-cache*' -and $_.LastWriteTime -lt (Get-Date).AddDays(-1) } | ForEach-Object { $_.FullName })
  }

  return @(
    @{ Name = 'CapCut cache (drafts, projects and effects are not touched)'; App = 'CapCut'; Paths = @("$L\CapCut\User Data\Cache", "$L\CapCut\User Data\LVOPTmp", "$L\CapCut\User Data\Crash", "$L\CapCut\User Data\Log") },
    @{ Name = 'HyperFrames extract cache'; App = 'HyperFrames'; Paths = @("$L\Temp\hyperframes-extract-cache-u") },
    @{ Name = 'Chrome AI model (Gemini Nano, ~4 GB; comes back unless its chrome://flags entry is off)'; App = 'chrome'; Paths = @("$L\Google\Chrome\User Data\OptGuideOnDeviceModel") },
    @{ Name = 'Chrome component caches'; App = 'chrome'; Paths = @("$L\Google\Chrome\User Data\component_crx_cache", "$L\Google\Chrome\User Data\optimization_guide_model_store", "$L\Google\Chrome\User Data\SODALanguagePacks", "$L\Google\Chrome\User Data\SODA", "$L\Google\Chrome\User Data\screen_ai", "$L\Google\Chrome\User Data\WasmTtsEngine") },
    @{ Name = 'Chrome profile caches (Cache, Code Cache, GPUCache of every profile only)'; App = 'chrome'; Paths = $chromeCaches },
    @{ Name = 'VS Code caches'; App = 'Code'; Paths = @("$R\Code\CachedExtensionVSIXs", "$R\Code\CachedData", "$R\Code\Cache", "$R\Code\Crashpad") },
    @{ Name = 'Office add-in and cache folders'; App = 'WINWORD|EXCEL|POWERPNT|OUTLOOK'; Paths = @("$L\Microsoft\Office\16.0\WEF", "$L\Microsoft\Office\16.0\WebServiceCache", "$L\Microsoft\Office\16.0\SmartLookupCache", "$L\Microsoft\Office\16.0\ResourceInfoCache", "$L\Microsoft\Office\16.0\BackstageInAppNavCache", "$L\Microsoft\Office\16.0\PersistentMapCache") },
    @{ Name = 'Wispr Flow old versions (newest kept)'; App = 'Wispr'; Paths = $wispr },
    @{ Name = 'Leftover app updater folders (pending installers)'; App = ''; Paths = @("$L\canva-updater", "$L\obsidian-updater", "$L\antigravity-updater", "$L\@zcodedesktop-updater", "$L\@opencode-aidesktop-updater") },
    @{ Name = 'Canva cache'; App = 'Canva'; Paths = @("$R\Canva\Cache", "$R\Canva\Code Cache") },
    @{ Name = 'Electron download caches'; App = ''; Paths = @("$L\electron", "$L\electron-builder\Cache") },
    @{ Name = 'pnpm store (re-downloads on the next install)'; App = ''; Paths = @("$L\pnpm", "$Pkg\pnpm") },
    @{ Name = 'Playwright browsers (run playwright install again when needed)'; App = ''; Paths = @("$L\ms-playwright", "$L\ms-playwright-go") },
    @{ Name = 'Codex npm cache'; App = ''; Paths = @("$Pkg\npm-cache") },
    @{ Name = 'Old Codex runtimes (*.previous-*)'; App = ''; Paths = $oldCodex },
    @{ Name = 'rembg background-removal models (download again when used)'; App = ''; Paths = @("$H\.rembg\models") },
    @{ Name = 'Gradle caches and wrapper (next Vboard build downloads them again: 5-10 min, needs internet)'; App = ''; Paths = @("$H\.gradle\caches", "$H\.gradle\wrapper") },
    @{ Name = 'HyperFrames render history older than 2 days (rollback copies only)'; App = 'hyperframes'; Paths = $hfOld },
    @{ Name = 'Crash dumps and Edge leftovers'; App = 'msedge'; Paths = @("$L\CrashDumps", "$L\Microsoft\Edge\User Data\ProvenanceData", "$L\Microsoft\Edge\User Data\Crashpad") },
    @{ Name = 'User temp older than 1 day (not the claude folder)'; App = ''; Paths = $tempOld }
  )
}

# Tier 2: needs an elevated (admin) PowerShell. Each step: name, what it does.
# pagefile is a setting, not a deletion; it applies after a reboot.
$Tier2Steps = @('windows-temp', 'google-updater', 'mongo-log', 'windows-update-cache', 'dism-component', 'pagefile')
