$ErrorActionPreference = "Stop"

$scriptDir = Split-Path -Parent $MyInvocation.MyCommand.Path
$rootDir = Split-Path -Parent $scriptDir
$configPath = Join-Path $scriptDir "codex_proxy_config.json"

function Get-DefaultCodexPath {
    $candidate = Join-Path $env:LOCALAPPDATA "Packages\OpenAI.Codex_2p2nqsd0c76g0\LocalCache\Local\OpenAI\Codex\bin\codex.exe"
    if (Test-Path $candidate) {
        return $candidate
    }

    $command = Get-Command codex.exe -ErrorAction SilentlyContinue
    if ($command) {
        return $command.Source
    }

    throw "codex.exe was not found. Open tools\\codex_proxy_app.py first and choose the Codex path."
}

function Get-Config {
    if (Test-Path $configPath) {
        return Get-Content $configPath -Raw | ConvertFrom-Json
    }

    return [pscustomobject]@{
        codex_path = Get-DefaultCodexPath
        host       = "127.0.0.1"
        port       = "7890"
        scheme     = "http"
        mode       = "desktop"
    }
}

$config = Get-Config
$proxyUrl = "{0}://{1}:{2}" -f $config.scheme, $config.host, $config.port

$env:HTTP_PROXY = $proxyUrl
$env:HTTPS_PROXY = $proxyUrl
$env:ALL_PROXY = $proxyUrl
$env:http_proxy = $proxyUrl
$env:https_proxy = $proxyUrl
$env:all_proxy = $proxyUrl
$env:NO_PROXY = "localhost,127.0.0.1,::1"
$env:no_proxy = "localhost,127.0.0.1,::1"

$arguments = @()
if ($config.mode -eq "desktop") {
    $arguments += "app"
}

Write-Host "Starting Codex with proxy $proxyUrl ..."
Start-Process -FilePath $config.codex_path -ArgumentList $arguments -WorkingDirectory $rootDir
