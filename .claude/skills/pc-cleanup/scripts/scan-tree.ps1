# pc-cleanup: READ-ONLY full size map of a drive. Changes nothing. Takes about 2-3 minutes on C:.
# Run:  powershell -NoProfile -ExecutionPolicy Bypass -File "...\scan-tree.ps1"              (whole C:\)
#       powershell -NoProfile -ExecutionPolicy Bypass -File "...\scan-tree.ps1" -Root 'C:\Users\parth\.cache'
# Output folder: %USERPROFILE%\pc-cleanup-logs\tree-<time>\ (dirs.tsv, bigfiles.tsv, meta.txt)
param(
  [string]$Root = 'C:\',
  [int]$Top = 40
)
$H = $env:USERPROFILE
$out = Join-Path $H ("pc-cleanup-logs\tree-{0}" -f (Get-Date -Format 'yyyyMMdd-HHmmss'))
Add-Type -Path (Join-Path $PSScriptRoot 'scan-tree.cs')
[Scan]::Run($Root, $out)
"Root: $Root   Output: $out"
Get-Content -LiteralPath (Join-Path $out 'meta.txt')
"Biggest folders (depth 6):"
Get-Content -LiteralPath (Join-Path $out 'dirs.tsv') | Select-Object -First $Top | ForEach-Object {
  $p = $_ -split "`t"
  "{0,8:N2} GB  {1}" -f ([int64]$p[0] / 1GB), $p[1]
}
"Files over 300 MB:"
Get-Content -LiteralPath (Join-Path $out 'bigfiles.tsv') | Select-Object -First 25 | ForEach-Object {
  $p = $_ -split "`t"
  "{0,8:N2} GB  {1}" -f ([int64]$p[0] / 1GB), $p[1]
}
