param([ValidateSet('project1','project2','project3','project4','project5')][string]$Variant = 'project5')
$ErrorActionPreference = 'Stop'
. (Join-Path $PSScriptRoot 'tools\idf_common.ps1')
$idf = Get-DeliveryIdf
$env:IDF_COMPONENT_CACHE_PATH = Join-Path $PSScriptRoot '.idf-component-cache'
if ([string]::IsNullOrWhiteSpace($env:IDF_PY_BUILD_JOBS)) { $env:IDF_PY_BUILD_JOBS = '2' }
if ([string]::IsNullOrWhiteSpace($env:CCACHE_DIR)) { $env:CCACHE_DIR = Join-Path $PSScriptRoot '.ccache' }
Push-Location -LiteralPath $PSScriptRoot
try {
    $boardName = "gotry-shield-aiot11-$Variant"
    & $idf.Python (Join-Path $PSScriptRoot 'scripts\build.py') gotry-shield-aiot11 --name $boardName --language en-US --wake-word hiesp
    if ($LASTEXITCODE -ne 0) { throw "XiaoZhi $Variant build failed: $LASTEXITCODE" }
    $buildPath = Join-Path $PSScriptRoot 'build'
    $firmwarePath = Join-Path $PSScriptRoot "firmware\$Variant"
    New-Item -ItemType Directory -Path $firmwarePath -Force | Out-Null
    $images = [ordered]@{
        'bootloader\bootloader.bin' = 'bootloader.bin'
        'partition_table\partition-table.bin' = 'partition-table.bin'
        'ota_data_initial.bin' = 'ota_data_initial.bin'
        'xiaozhi.bin' = 'xiaozhi.bin'
        'generated_assets.bin' = 'assets.bin'
        'merged-binary.bin' = "opendot-aiot11-$Variant.bin"
    }
    foreach ($item in $images.GetEnumerator()) {
        Copy-Item -LiteralPath (Join-Path $buildPath $item.Key) -Destination (Join-Path $firmwarePath $item.Value) -Force
    }
    $checksums = foreach ($name in $images.Values) {
        '{0}  {1}' -f (Get-DeliverySha256 -Path (Join-Path $firmwarePath $name)), $name
    }
    $checksums | Set-Content -LiteralPath (Join-Path $firmwarePath 'SHA256SUMS.txt') -Encoding ASCII
    Write-Host "Build complete: firmware\$Variant\opendot-aiot11-$Variant.bin at 0x0"
} finally { Pop-Location }
