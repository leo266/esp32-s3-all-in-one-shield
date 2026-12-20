$ErrorActionPreference = 'Stop'
. (Join-Path $PSScriptRoot 'tools\idf_common.ps1')
$idf = Get-DeliveryIdf
$env:IDF_COMPONENT_CACHE_PATH = Join-Path $PSScriptRoot '.idf-component-cache'
if ([string]::IsNullOrWhiteSpace($env:IDF_PY_BUILD_JOBS)) {
    $env:IDF_PY_BUILD_JOBS = '2'
}
if ([string]::IsNullOrWhiteSpace($env:CCACHE_DIR)) {
    $env:CCACHE_DIR = Join-Path $PSScriptRoot '.ccache'
}
Push-Location -LiteralPath $PSScriptRoot
try {
    # Generate before compilation: the upstream ALL target can race C++ sources
    # on a clean offline build when this generated header is absent.
    & $idf.Python (Join-Path $PSScriptRoot 'scripts\gen_lang.py') --language en-US --output (Join-Path $PSScriptRoot 'main\assets\lang_config.h')
    if ($LASTEXITCODE -ne 0) { throw 'Language header generation failed' }
    & $idf.Python (Join-Path $PSScriptRoot 'scripts\build.py') bread-compact-wifi-s3cam --name xiaozhi-peripheral-control --language en-US --wake-word hiesp
    if ($LASTEXITCODE -ne 0) { throw "Canonical XiaoZhi build failed: $LASTEXITCODE" }

    $buildPath = Join-Path $PSScriptRoot 'build'
    $firmwarePath = Join-Path $PSScriptRoot 'firmware'
    New-Item -ItemType Directory -Path $firmwarePath -Force | Out-Null
    $images = [ordered]@{
        'bootloader\bootloader.bin' = 'bootloader.bin'
        'partition_table\partition-table.bin' = 'partition-table.bin'
        'ota_data_initial.bin' = 'ota_data_initial.bin'
        'xiaozhi.bin' = 'xiaozhi.bin'
        'generated_assets.bin' = 'assets.bin'
        'merged-binary.bin' = 'xiaozhi-peripheral-control.bin'
    }
    foreach ($image in $images.GetEnumerator()) {
        Copy-Item -LiteralPath (Join-Path $buildPath $image.Key) -Destination (Join-Path $firmwarePath $image.Value) -Force
    }
    Copy-Item -LiteralPath (Join-Path $firmwarePath 'xiaozhi-peripheral-control.bin') -Destination (Join-Path $PSScriptRoot 'xiaozhi-peripheral-control.bin') -Force
    $checksums = foreach ($name in $images.Values) {
        '{0}  {1}' -f (Get-DeliverySha256 -Path (Join-Path $firmwarePath $name)), $name
    }
    $checksums | Set-Content -LiteralPath (Join-Path $firmwarePath 'SHA256SUMS.txt') -Encoding ASCII
    Write-Host "Build complete. Merged BIN at 0x0: $PSScriptRoot\xiaozhi-peripheral-control.bin"
} finally {
    Pop-Location
}
