# pc-cleanup: READ-ONLY scan of C:. Deletes and changes nothing.
# Run:  powershell -NoProfile -ExecutionPolicy Bypass -File "E:\Business\Brains\Parth_Brain\.claude\skills\pc-cleanup\scripts\scan-c.ps1"
# Takes about 1-2 minutes (it measures every Tier 1 folder).
. "$PSScriptRoot\targets.ps1"

function Show-Free([string]$when) {
  $d = Get-PSDrive C
  "{0}: C: free {1:N2} GB of {2:N1} GB" -f $when, ($d.Free / 1GB), (($d.Used + $d.Free) / 1GB)
}

$isAdmin = ([Security.Principal.WindowsPrincipal][Security.Principal.WindowsIdentity]::GetCurrent()).IsInRole([Security.Principal.WindowsBuiltInRole]::Administrator)
$running = @(Get-Process -ErrorAction SilentlyContinue | Select-Object -ExpandProperty ProcessName -Unique)

Show-Free 'now'
"Running as administrator: $isAdmin"
""

# ---- Tier 1: what clean-tier1.ps1 would remove -------------------------------------------
"== TIER 1 - safe caches (clean-tier1.ps1 removes these after Parth's yes)"
$t1Total = 0.0
foreach ($g in Get-Tier1) {
  $sz = 0.0; $n = 0
  foreach ($p in $g.Paths) { $s = Get-SizeGB $p; if ($s -gt 0) { $sz += $s; $n++ } }
  $t1Total += $sz
  $busy = ''
  if ($g.App -and ($running | Where-Object { $_ -match $g.App })) { $busy = '   [app running: close it first]' }
  "{0,8:N2} GB  {1}  ({2} folder(s)){3}" -f $sz, $g.Name, $n, $busy
}
"{0,8:N2} GB  TOTAL TIER 1" -f $t1Total
""

# ---- Keep-list: must still be present after any cleanup ------------------------------------
"== KEEP-LIST - must stay (Parth's final call 2026-12-11)"
$ud = "$L\Google\Chrome\User Data"
$profiles = @(Get-ChildItem -LiteralPath $ud -Directory -Force -ErrorAction SilentlyContinue | Where-Object { $_.Name -match '^(Default|Profile \d+)$' })
$okProfiles = 0
foreach ($pr in $profiles) {
  $hasData = (Test-Path -LiteralPath (Join-Path $pr.FullName 'Bookmarks')) -or (Test-Path -LiteralPath (Join-Path $pr.FullName 'Login Data'))
  if ($hasData) { $okProfiles++ }
}
"  Chrome profiles: {0} found, {1} with Bookmarks or Login Data" -f $profiles.Count, $okProfiles
foreach ($item in @(
    @{ Name = 'Slack';                       Path = "$R\Slack" },
    @{ Name = 'Slack (local data)';          Path = "$L\slack" },
    @{ Name = 'Zoom';                        Path = "$R\Zoom" },
    @{ Name = 'Zoom (local data)';           Path = "$L\Zoom" },
    @{ Name = '/watch whisperx venv';        Path = "$H\.cache\watch\whisperx-venv" },
    @{ Name = '/watch cache folder';         Path = "$H\.cache\watch" },
    @{ Name = 'CapCut 3.9.0 installer';      Path = "$H\Downloads\capcut-3-9-0-1459.exe" },
    @{ Name = 'CapCut user data';            Path = "$L\CapCut\User Data" },
    @{ Name = 'Brain watch skill';           Path = 'E:\Business\Brains\Parth_Brain\.claude\skills\watch' }
  )) {
  $exists = Test-Path -LiteralPath $item.Path
  $state = if ($exists) { 'OK' } elseif ($item.Name -like 'Slack*') { 'NOT FOUND' } else { 'MISSING' }
  "  {0,-8} {1}" -f $state, $item.Name
}
""

# ---- Tier 2: admin steps (admin-tier2.ps1) ------------------------------------------------
"== TIER 2 - admin steps (admin-tier2.ps1, needs an elevated PowerShell)"
$cs = Get-CimInstance Win32_ComputerSystem
"  Pagefile automatic: {0}" -f $cs.AutomaticManagedPagefile
Get-CimInstance Win32_PageFileSetting -ErrorAction SilentlyContinue | ForEach-Object {
  "  Pagefile setting: {0} initial={1} MB max={2} MB  (target: 4096 / 12288, applies after reboot)" -f $_.Name, $_.InitialSize, $_.MaximumSize
}
"  C:\Windows\Temp                                  {0,6:N2} GB" -f (Get-SizeGB 'C:\Windows\Temp')
"  C:\Windows\SoftwareDistribution\Download         {0,6:N2} GB" -f (Get-SizeGB 'C:\Windows\SoftwareDistribution\Download')
"  Google Updater crx_cache                         {0,6:N2} GB" -f (Get-SizeGB 'C:\Program Files (x86)\Google\GoogleUpdater\crx_cache')
"  MongoDB mongod.log                               {0,6:N2} GB" -f (Get-SizeGB 'C:\Program Files\MongoDB\Server\8.0\log\mongod.log')
""

Show-Free 'now (after scan, nothing was changed)'
