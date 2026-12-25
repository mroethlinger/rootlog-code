<#  Icinga plugin: measures how long DFSR needs to replicate a test file.
    Run on the SOURCE member. It rewrites a small probe file in the replicated folder and polls the
    DESTINATION until the new content arrives. Only the source clock is used (no clock skew).
    -DestinationPath must be the member's direct share, never the DFS namespace path.
    Exit 0=OK 1=WARN 2=CRIT 3=UNKNOWN  #>
param(
  [Parameter(Mandatory)][string]$SourcePath,        # e.g. D:\Shares\Data\_monitoring
  [Parameter(Mandatory)][string]$DestinationPath,   # e.g. \\SERVER2\Data$\_monitoring
  [Parameter(Mandatory)][string]$PartnerName,
  [int]$Warning = 60,
  [int]$Critical = 300,
  [int]$Timeout = 360,
  [int]$PollSeconds = 2
)
$ErrorActionPreference = 'Stop'
try {
  if (-not (Test-Path -LiteralPath $SourcePath))      { throw "source folder missing: $SourcePath" }
  if (-not (Test-Path -LiteralPath $DestinationPath)) { throw "destination not reachable: $DestinationPath" }
  # one fixed file per direction: updates instead of create/delete churn. .txt is not in the DFSR default filter.
  $name  = "dfsr-probe_$($env:COMPUTERNAME)_to_$PartnerName.txt" -replace '[^\w\.\-]', '_'
  $src   = Join-Path $SourcePath $name
  $dst   = Join-Path $DestinationPath $name
  $token = "$([guid]::NewGuid()) $([DateTime]::UtcNow.ToString('o'))"
  Set-Content -LiteralPath $src -Value $token -Encoding ASCII
  $sw = [System.Diagnostics.Stopwatch]::StartNew()
  $arrived = $false
  while ($sw.Elapsed.TotalSeconds -lt $Timeout) {
    try { if ((Get-Content -LiteralPath $dst -TotalCount 1) -eq $token) { $arrived = $true; break } } catch { }
    Start-Sleep -Seconds $PollSeconds
  }
  $sec = [int][math]::Round($sw.Elapsed.TotalSeconds)
  if (-not $arrived) {
    Write-Output "DFSR REPLICATION CRITICAL: probe not received by $PartnerName within $Timeout s | replication_time=${Timeout}s;$Warning;$Critical;0"
    exit 2
  }
  $code = 0
  if ($sec -ge $Warning)  { $code = 1 }
  if ($sec -ge $Critical) { $code = 2 }
  $label = @('OK','WARNING','CRITICAL')[$code]
  Write-Output "DFSR REPLICATION ${label}: probe reached $PartnerName after $sec s | replication_time=${sec}s;$Warning;$Critical;0"
  exit $code
} catch {
  Write-Output "DFSR REPLICATION UNKNOWN: $($_.Exception.Message)"
  exit 3
}
