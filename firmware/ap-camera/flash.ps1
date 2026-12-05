param([Parameter(Mandatory=$true)][ValidatePattern('^COM[0-9]+$')][string]$Port)
$ErrorActionPreference = 'Stop'
& (Join-Path $PSScriptRoot 'build.ps1')
. (Join-Path $PSScriptRoot 'tools\idf_common.ps1')
$idf = Get-DeliveryIdf
Push-Location -LiteralPath $PSScriptRoot
try { Invoke-DeliveryIdf -Idf $idf -IdfArguments @('-p',$Port,'-b','460800','flash') }
finally { Pop-Location }
