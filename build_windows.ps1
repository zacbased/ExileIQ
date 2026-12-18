$ErrorActionPreference = "Stop"

Write-Host "Building ExileIQ Windows package..." -ForegroundColor Cyan
py -3.11 -m venv .venv
.\.venv\Scripts\python.exe -m pip install --upgrade pip
.\.venv\Scripts\python.exe -m pip install -e ".[dev]"
.\.venv\Scripts\python.exe -m pytest
.\.venv\Scripts\pyinstaller.exe --noconfirm --clean --windowed --name ExileIQ --paths src src\exileiq\app.py
Write-Host "Build complete: dist\ExileIQ\ExileIQ.exe" -ForegroundColor Green
