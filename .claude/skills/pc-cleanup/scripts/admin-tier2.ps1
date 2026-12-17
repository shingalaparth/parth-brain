# pc-cleanup Tier 2: admin steps. Needs an ELEVATED PowerShell to apply.
# DRY RUN by default (works without admin, prints what it would do). -Apply does the work.
# Steps (default all): windows-temp, google-updater, mongo-log, windows-update-cache, dism-component, pagefile
#
# Dry run (no admin needed):
#   powershell -NoProfile -ExecutionPolicy Bypass -File "...\admin-tier2.ps1"
# Apply (asks Windows for admin; output goes to a log file, the elevated window closes by itself):
#   Start-Process -FilePath "$env:SystemRoot\System32\WindowsPowerShell\v1.0\powershell.exe" -Verb RunAs -Wait -ArgumentList '-NoProfile -ExecutionPolicy Bypass -File "E:\Business\Brains\Parth_Brain\.claude\skills\pc-cleanup\scripts\admin-tier2.ps1" -Apply'
param(
  [switch]$Apply,
  [string[]]$Steps = @('windows-temp', 'google-updater', 'mongo-log', 'windows-update-cache', 'dism-component', 'pagefile')
)
. "$PSScriptRoot\targets.ps1"

$logDir = Join-Path $H 'pc-cleanup-logs'
New-Item -ItemType Directory -Force -Path $logDir | Out-Null
$logFile = Join-Path $logDir ("tier2-{0}-{1}.txt" -f $(if ($Apply) { 'apply' } else { 'dryrun' }), (Get-Date -Format 'yyyyMMdd-HHmmss'))

function Write-Log([string]$msg) {
  $msg
  Add-Content -LiteralPath $logFile -Value $msg -Encoding utf8
}
function Get-FreeGB { [math]::Round((Get-PSDrive C).Free / 1GB, 2) }

$isAdmin = ([Security.Principal.WindowsPrincipal][Security.Principal.WindowsIdentity]::GetCurrent()).IsInRole([Security.Principal.WindowsBuiltInRole]::Administrator)
$mode = if ($Apply) { 'APPLY' } else { 'DRY RUN (nothing changed)' }
Write-Log "pc-cleanup Tier 2 - $mode - admin: $isAdmin - $(Get-Date -Format 's')"
if ($Apply -and -not $isAdmin) {
  Write-Log "NOT ELEVATED. Nothing was changed. Run it with the elevation command shown in SKILL.md (Start-Process ... -Verb RunAs)."
  exit 1
}
$freeStart = Get-FreeGB
Write-Log "C: free at start: $freeStart GB"

function Clear-Children([string]$dir) {
  if (-not (Test-Path -LiteralPath $dir)) { Write-Log "   missing: $dir"; return }
  $before = Get-SizeGB $dir
  if (-not $Apply) { Write-Log ("   would empty {0,6:N2} GB  {1}" -f $before, $dir); return }
  Get-ChildItem -LiteralPath $dir -Force -ErrorAction SilentlyContinue | ForEach-Object {
    Remove-Item -LiteralPath $_.FullName -Recurse -Force -ErrorAction SilentlyContinue
  }
  $after = Get-SizeGB $dir
  Write-Log ("   emptied {0,6:N2} GB, {1:N2} GB still in use  {2}" -f ($before - $after), $after, $dir)
}

foreach ($step in $Steps) {
  Write-Log ""
  switch ($step) {

    'windows-temp' {
      Write-Log "## Windows temp folder (C:\Windows\Temp)"
      Clear-Children 'C:\Windows\Temp'
    }

    'google-updater' {
      Write-Log "## Google Updater crx cache"
      Clear-Children 'C:\Program Files (x86)\Google\GoogleUpdater\crx_cache'
    }

    'mongo-log' {
      Write-Log "## MongoDB log (cleared, not deleted; only when mongod is not running)"
      $m = 'C:\Program Files\MongoDB\Server\8.0\log\mongod.log'
      $running = [bool](Get-Process mongod -ErrorAction SilentlyContinue)
      if (-not (Test-Path -LiteralPath $m)) { Write-Log "   missing: $m" }
      elseif ($running) { Write-Log "   SKIPPED: mongod is running" }
      elseif (-not $Apply) { Write-Log ("   would clear {0:N2} GB  {1}" -f (Get-SizeGB $m), $m) }
      else {
        $before = Get-SizeGB $m
        Clear-Content -LiteralPath $m -ErrorAction SilentlyContinue
        Write-Log ("   cleared {0:N2} GB  {1}" -f $before, $m)
      }
    }

    'windows-update-cache' {
      Write-Log "## Windows Update download cache (service stopped and started again)"
      $dl = 'C:\Windows\SoftwareDistribution\Download'
      if (-not $Apply) { Write-Log ("   would empty {0,6:N2} GB  {1} (stop and start wuauserv)" -f (Get-SizeGB $dl), $dl) }
      else {
        try {
          Stop-Service wuauserv -Force -ErrorAction Stop
          Clear-Children $dl
        } finally {
          Start-Service wuauserv -ErrorAction SilentlyContinue
          Write-Log ("   wuauserv status: {0}" -f (Get-Service wuauserv).Status)
        }
      }
    }

    'dism-component' {
      Write-Log "## Windows component store cleanup (StartComponentCleanup, NO /ResetBase)"
      if (-not $isAdmin) { Write-Log "   needs admin: the analysis is skipped in this run"; continue }
      $an = & DISM.exe /Online /Cleanup-Image /AnalyzeComponentStore 2>&1
      $an | Where-Object { $_ -match 'Reclaimable|Component Store Cleanup Recommended|Size of Component Store' } | ForEach-Object { Write-Log "   $_" }
      if (-not $Apply) { Write-Log "   would run: DISM /Online /Cleanup-Image /StartComponentCleanup (takes minutes)"; continue }
      $out = & DISM.exe /Online /Cleanup-Image /StartComponentCleanup 2>&1
      $out | Select-Object -Last 3 | ForEach-Object { Write-Log "   $_" }
    }

    'pagefile' {
      Write-Log "## Pagefile: fixed size 4096 MB start / 12288 MB max (applies after a reboot)"
      $cs = Get-CimInstance Win32_ComputerSystem
      $ps = Get-CimInstance Win32_PageFileSetting -ErrorAction SilentlyContinue
      $already = (-not $cs.AutomaticManagedPagefile) -and $ps -and ($ps.InitialSize -eq 4096) -and ($ps.MaximumSize -eq 12288)
      if ($already) { Write-Log "   already set (4096 / 12288). Nothing to do."; continue }
      Write-Log ("   now: automatic={0}, setting={1}" -f $cs.AutomaticManagedPagefile, $(if ($ps) { "$($ps.InitialSize)/$($ps.MaximumSize)" } else { 'none' }))
      if (-not $Apply) { Write-Log "   would set: automatic off, 4096 / 12288 MB"; continue }
      Set-CimInstance -InputObject $cs -Property @{ AutomaticManagedPagefile = $false }
      if ($ps) {
        Set-CimInstance -InputObject $ps -Property @{ InitialSize = [uint32]4096; MaximumSize = [uint32]12288 }
      } else {
        New-CimInstance -ClassName Win32_PageFileSetting -Property @{ Name = 'C:\pagefile.sys'; InitialSize = [uint32]4096; MaximumSize = [uint32]12288 } | Out-Null
      }
      $ps2 = Get-CimInstance Win32_PageFileSetting -ErrorAction SilentlyContinue
      Write-Log ("   after: automatic={0}, setting={1}/{2} (reboot to apply)" -f (Get-CimInstance Win32_ComputerSystem).AutomaticManagedPagefile, $ps2.InitialSize, $ps2.MaximumSize)
    }

    default { Write-Log "## unknown step: $step" }
  }
}

Write-Log ""
$freeEnd = Get-FreeGB
if ($Apply) { Write-Log ("DONE. C: free {0} -> {1} GB. Reboot to apply the pagefile change if it was set." -f $freeStart, $freeEnd) }
else { Write-Log "DRY RUN finished. Nothing was changed." }
Write-Log "Log: $logFile"
