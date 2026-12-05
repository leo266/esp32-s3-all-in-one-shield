$ErrorActionPreference = 'Stop'

function Get-DeliveryIdf {
    if ([string]::IsNullOrWhiteSpace($env:IDF_PATH)) {
        throw 'ESP-IDF is not activated. Open an ESP-IDF 6.1 terminal, then run this script again. See README.md.'
    }
    $idfPy = Join-Path $env:IDF_PATH 'tools\idf.py'
    $versionFile = Join-Path $env:IDF_PATH 'tools\cmake\version.cmake'
    if (-not (Test-Path -LiteralPath $idfPy) -or -not (Test-Path -LiteralPath $versionFile)) {
        throw 'IDF_PATH does not point to a complete ESP-IDF installation.'
    }
    $versionText = Get-Content -LiteralPath $versionFile -Raw
    if ($versionText -notmatch 'set\(IDF_VERSION_MAJOR\s+6\)' -or
        $versionText -notmatch 'set\(IDF_VERSION_MINOR\s+1\)') {
        throw 'This delivery requires ESP-IDF 6.1.x. Activate that version before building.'
    }
    $patchVersion = [regex]::Match($versionText, 'set\(IDF_VERSION_PATCH\s+(\d+)\)').Groups[1].Value
    $env:ESP_IDF_VERSION = '6.1'
    $env:IDF_VERSION = "6.1.$patchVersion"
    $env:IDF_COMPONENT_MANAGER = '1'
    $env:IDF_COMPONENT_CHECK_NEW_VERSION = '0'
    $env:PYTHONUTF8 = '1'

    $pythonExe = $null
    if (-not [string]::IsNullOrWhiteSpace($env:IDF_PYTHON_ENV_PATH)) {
        $candidate = Join-Path $env:IDF_PYTHON_ENV_PATH 'Scripts\python.exe'
        if (Test-Path -LiteralPath $candidate) { $pythonExe = $candidate }
    }
    if (-not $pythonExe) {
        $pythonCommand = Get-Command python -ErrorAction SilentlyContinue
        if ($pythonCommand) { $pythonExe = $pythonCommand.Source }
    }
    if (-not $pythonExe) { throw 'Python was not found. Activate the ESP-IDF 6.1 environment.' }
    foreach ($tool in @('cmake', 'ninja', 'xtensa-esp32s3-elf-gcc')) {
        if (-not (Get-Command $tool -ErrorAction SilentlyContinue)) {
            throw "Missing tool: $tool. Open a fully activated ESP-IDF 6.1 terminal."
        }
    }
    return [PSCustomObject]@{ Python = $pythonExe; IdfPy = $idfPy }
}

function Invoke-DeliveryIdf {
    param($Idf, [string[]]$IdfArguments)
    & $Idf.Python $Idf.IdfPy @IdfArguments
    if ($LASTEXITCODE -ne 0) {
        throw "ESP-IDF failed with exit code $LASTEXITCODE."
    }
}

function Get-DeliverySha256 {
    param([string]$Path)
    # .NET works in Windows PowerShell even when utility-module autoloading
    # is unavailable in a terminal launched by another PowerShell version.
    $algorithm = [Security.Cryptography.SHA256]::Create()
    $stream = [IO.File]::OpenRead($Path)
    try {
        return [BitConverter]::ToString($algorithm.ComputeHash($stream)).Replace('-', '')
    } finally {
        $stream.Dispose()
        $algorithm.Dispose()
    }
}
