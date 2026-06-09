$ErrorActionPreference = "Stop"

$Root = Resolve-Path (Join-Path $PSScriptRoot "..")
$Venv = Join-Path $Root ".venv-desktop"
$Python = Join-Path $Venv "Scripts\python.exe"

if (-not (Test-Path $Python)) {
  py -3.10 -m venv $Venv
}

& $Python -m pip install --upgrade pip
& $Python -m pip install -r (Join-Path $PSScriptRoot "requirements.txt")

& $Python -m PyInstaller `
  --noconfirm `
  --clean `
  --windowed `
  --onefile `
  --name "SignBridge" `
  --add-data "$Root\src;src" `
  (Join-Path $PSScriptRoot "signbridge_desktop.py")

Write-Host ""
Write-Host "Built executable:"
Write-Host (Join-Path $Root "dist\SignBridge.exe")
