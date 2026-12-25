<#  Icinga plugin: DFSR backlog for one replication group / folder / direction.
    Needs the DFSR PowerShell module (RSAT-DFS-Mgmt-Con). Exit 0=OK 1=WARN 2=CRIT 3=UNKNOWN  #>
param(
  [Parameter(Mandatory)][string]$GroupName,
  [Parameter(Mandatory)][string]$FolderName,
  [Parameter(Mandatory)][string]$Source,
  [Parameter(Mandatory)][string]$Destination,
  [int]$Warning = 100,
  [int]$Critical = 1000,
  [int]$StuckMinutes = 120,
  [string]$StateDir = "$env:ProgramData\IcingaDfsr"
)
$ErrorActionPreference = 'Stop'
try {
  $out = Get-DfsrBacklog -GroupName $GroupName -FolderName $FolderName `
         -SourceComputerName $Source -DestinationComputerName $Destination -ErrorAction Stop -Verbose 4>&1
  $verbose = @($out | Where-Object { $_ -is [System.Management.Automation.VerboseRecord] })
  $files   = @($out | Where-Object { $_ -isnot [System.Management.Automation.VerboseRecord] })
  $count = $files.Count
  # the cmdlet lists at most 100 files; the total is only in the verbose message
  if ($count -ge 100) {
    $m = $verbose | ForEach-Object { if ($_.Message -match ':\s*(\d+)\s*\.?\s*$') { [int]$Matches[1] } } | Select-Object -Last 1
    if ($m -gt $count) { $count = $m }
  }
  New-Item -ItemType Directory -Force -Path $StateDir | Out-Null
  $key = ("$GroupName-$FolderName-$Source-$Destination" -replace '[^\w\-]', '_')
  $stateFile = Join-Path $StateDir "backlog-$key.json"
  $now = [DateTime]::UtcNow
  $since = $now; $low = $count
  if ($count -gt 0 -and (Test-Path $stateFile)) {
    $s = Get-Content $stateFile -Raw | ConvertFrom-Json
    if ($count -ge [int]$s.low) { $since = ([DateTime]$s.since).ToUniversalTime(); $low = [int]$s.low }
  }
  @{ since = $since.ToString('o'); low = $low } | ConvertTo-Json | Set-Content $stateFile
  $stuck = if ($count -gt 0) { [int]($now - $since).TotalMinutes } else { 0 }

  $code = 0
  if ($count -ge $Warning) { $code = 1 }
  if ($count -ge $Critical -or $stuck -ge $StuckMinutes) { $code = 2 }
  $label = @('OK','WARNING','CRITICAL')[$code]
  Write-Output "DFSR BACKLOG ${label}: $count files $Source -> $Destination ($GroupName/$FolderName), not decreasing for $stuck min | backlog=$count;$Warning;$Critical;0 stuck_minutes=$stuck;;$StuckMinutes;0"
  exit $code
} catch {
  Write-Output "DFSR BACKLOG UNKNOWN: $($_.Exception.Message)"
  exit 3
}
