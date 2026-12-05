param(
    [Parameter(Mandatory=$true)][ValidatePattern('^COM[0-9]+$')][string]$Port,
    [ValidateSet('project1','project2','project3','project4','project5')][string]$Variant='project5',
    [ValidateRange(9600,2000000)][int]$Baud=460800
)
$ErrorActionPreference='Stop'
& (Join-Path $PSScriptRoot 'build.ps1') -Variant $Variant
. (Join-Path $PSScriptRoot 'tools\idf_common.ps1')
$idf=Get-DeliveryIdf
Push-Location -LiteralPath $PSScriptRoot
try {
    # IDF writes the selected profile's program, partitions and shared assets.
    # Saved NVS is outside these ranges; no full-chip erase is requested.
    Invoke-DeliveryIdf -Idf $idf -IdfArguments @('-B','build','-p',$Port,'-b',"$Baud",'flash')
    Write-Host "Flashed $Variant to $Port. Release BOOT, then press RESET if needed."
} finally { Pop-Location }
