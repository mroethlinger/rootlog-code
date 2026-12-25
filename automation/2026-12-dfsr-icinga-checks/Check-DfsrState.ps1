<#  Icinga plugin: DFSR replicated folder state on this member. Exit 0=OK 1=WARN 2=CRIT 3=UNKNOWN #>
param([Parameter(Mandatory)][string]$GroupName, [Parameter(Mandatory)][string]$FolderName)
$ErrorActionPreference = 'Stop'
try {
  if ((Get-Service DFSR -ErrorAction Stop).Status -ne 'Running') { Write-Output 'DFSR STATE CRITICAL: service DFSR not running'; exit 2 }
  $i = Get-CimInstance -Namespace root\microsoftdfs -ClassName DfsrReplicatedFolderInfo -ErrorAction Stop |
       Where-Object { $_.ReplicationGroupName -eq $GroupName -and $_.ReplicatedFolderName -eq $FolderName }
  if (-not $i) { throw "replicated folder $GroupName/$FolderName not found" }
  $names = @('Uninitialized','Initialized','Initial Sync','Auto Recovery','Normal','In Error')
  $state = [int]$i.State
  $code = switch ($state) { 4 {0} 2 {1} 3 {1} default {2} }
  Write-Output "DFSR STATE $(@('OK','WARNING','CRITICAL')[$code]): $GroupName/$FolderName is $($names[$state]) | state=$state"
  exit $code
} catch { Write-Output "DFSR STATE UNKNOWN: $($_.Exception.Message)"; exit 3 }
