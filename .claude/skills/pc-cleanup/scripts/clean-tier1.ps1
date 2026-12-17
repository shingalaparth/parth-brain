# pc-cleanup Tier 1: removes the safe caches listed in targets.ps1 (Get-Tier1).
# DRY RUN by default: it only prints what it WOULD delete. Add -Apply to delete.
# Only run -Apply after Parth has said yes to the dry-run list.
#   Dry run:  powershell -NoProfile -ExecutionPolicy Bypass -File "...\clean-tier1.ps1"
#   Apply:    powershell -NoProfile -ExecutionPolicy Bypass -File "...\clean-tier1.ps1" -Apply
#   One group only:  add -Only "Chrome"
# A group is skipped while its app is running. Protected paths are never removed.
param(
  [switch]$Apply,
  [string]$Only = ''
)
. "$PSScriptRoot\targets.ps1"

$logDir = Join-Path $H 'pc-cleanup-logs'
New-Item -ItemType Directory -Force -Path $logDir | Out-Null
$logFile = Join-Path $logDir ("tier1-{0}-{1}.txt" -f $(if ($Apply) { 'apply' } else { 'dryrun' }), (Get-Date -Format 'yyyyMMdd-HHmmss'))

function Write-Log([string]$msg) {
  $msg
  Add-Content -LiteralPath $logFile -Value $msg -Encoding utf8
}

function Get-FreeGB { [math]::Round((Get-PSDrive C).Free / 1GB, 2) }

$mode = if ($Apply) { 'APPLY' } else { 'DRY RUN (nothing deleted)' }
Write-Log "pc-cleanup Tier 1 - $mode - $(Get-Date -Format 's')"
$freeStart = Get-FreeGB
Write-Log "C: free at start: $freeStart GB"
$running = @(Get-Process -ErrorAction SilentlyContinue | Select-Object -ExpandProperty ProcessName -Unique)
$wouldTotal = 0.0
$deletedTotal = 0.0

foreach ($g in Get-Tier1) {
  if ($Only -and ($g.Name -notlike "*$Only*")) { continue }
  Write-Log ""
  Write-Log "## $($g.Name)"
  if ($g.App -and ($running | Where-Object { $_ -match $g.App })) {
    Write-Log "   SKIPPED: the app matching '$($g.App)' is running. Close it and run again."
    continue
  }
  foreach ($p in $g.Paths) {
    if (-not $p -or -not (Test-Path -LiteralPath $p)) { continue }
    if (Test-Protected $p) { Write-Log "   PROTECTED, not touched: $p"; continue }
    $sz = Get-SizeGB $p
    if ($sz -le 0) { continue }
    if (-not $Apply) {
      Write-Log ("   would delete {0,6:N2} GB  {1}" -f $sz, $p)
      $wouldTotal += $sz
      continue
    }
    Remove-Item -LiteralPath $p -Recurse -Force -ErrorAction SilentlyContinue
    $left = if (Test-Path -LiteralPath $p) { Get-SizeGB $p } else { 0 }
    $gone = [math]::Round($sz - $left, 2)
    $deletedTotal += $gone
    if ($left -gt 0) {
      Write-Log ("   deleted {0,6:N2} GB, {1:N2} GB still locked (in use): {2}" -f $gone, $left, $p)
    } else {
      Write-Log ("   deleted {0,6:N2} GB  {1}" -f $gone, $p)
    }
  }
}

Write-Log ""
if ($Apply) {
  $freeEnd = Get-FreeGB
  Write-Log ("DONE. Removed about {0:N2} GB. C: free {1} -> {2} GB." -f $deletedTotal, $freeStart, $freeEnd)
} else {
  Write-Log ("DRY RUN total: would remove about {0:N2} GB. Nothing was deleted. Run with -Apply after Parth says yes." -f $wouldTotal)
}
Write-Log "Log: $logFile"
