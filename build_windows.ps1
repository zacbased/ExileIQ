$ErrorActionPreference = "Stop"

if (-not (Test-Path "vendor/exilelens/runtime/lua/bridge.lua")) {
    throw "The PoB2 engine submodule is missing. Run: git submodule update --init --recursive"
}

Write-Host "Building ExileIQ Windows package..." -ForegroundColor Cyan
py -3.11 -m venv .venv
.\.venv\Scripts\python.exe -m pip install --upgrade pip
.\.venv\Scripts\python.exe -m pip install -e ".[dev]"
.\.venv\Scripts\python.exe -m pytest
.\.venv\Scripts\pyinstaller.exe --noconfirm --clean --windowed --name ExileIQ --paths src --paths vendor/exilelens/src --hidden-import exilelens.worker --collect-submodules exilelens.items --hidden-import PySide6.QtCore --hidden-import PySide6.QtGui --hidden-import PySide6.QtWidgets --collect-all pynput --add-data "vendor/exilelens/runtime/lua;runtime/lua" src\exileiq\app.py
Copy-Item THIRD_PARTY_NOTICES.md dist\ExileIQ\THIRD_PARTY_NOTICES.md
Write-Host "Build complete: dist\ExileIQ\ExileIQ.exe" -ForegroundColor Green
