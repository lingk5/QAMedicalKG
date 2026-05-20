$ErrorActionPreference = "Stop"

$root = Split-Path -Parent $MyInvocation.MyCommand.Path
$python = "python"
$venvPath = Join-Path $root ".venv"
$venvPython = Join-Path $venvPath "Scripts\python.exe"
$mirror = "https://mirrors.aliyun.com/pypi/simple"

if (-not (Test-Path $venvPython)) {
    Write-Host "Creating virtual environment..."
    & $python -m venv $venvPath
}

Write-Host "Installing minimal dependencies from Aliyun mirror..."
& $venvPython -m pip install -i $mirror --upgrade pip
& $venvPython -m pip install -i $mirror -r (Join-Path $root "requirements-min.txt")

Write-Host ""
Write-Host "Done."
Write-Host "Activate with:"
Write-Host ".\.venv\Scripts\Activate.ps1"
