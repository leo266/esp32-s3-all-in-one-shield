$ErrorActionPreference = 'Stop'
. (Join-Path $PSScriptRoot 'tools\idf_common.ps1')
$idf = Get-DeliveryIdf
Push-Location -LiteralPath $PSScriptRoot
try {
    Invoke-DeliveryIdf -Idf $idf -IdfArguments @('-D','IDF_TARGET=esp32s3','build')
    Invoke-DeliveryIdf -Idf $idf -IdfArguments @('merge-bin','-o',(Join-Path $PSScriptRoot 'opendot-ap-camera.bin'))
    Write-Host 'Merged firmware: opendot-ap-camera.bin at 0x0'
    Write-Host ('SHA256: ' + (Get-DeliverySha256 (Join-Path $PSScriptRoot 'opendot-ap-camera.bin')))
} finally { Pop-Location }
