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
& dist\ExileIQ\ExileIQ.exe --exileiq-package-smoke
if ($LASTEXITCODE -ne 0) { throw "Packaged ExileIQ smoke test failed." }
Copy-Item README.md dist\ExileIQ\README.md
Copy-Item docs\USER_SETUP.md dist\ExileIQ\QUICK_SETUP.md
Copy-Item LICENSE dist\ExileIQ\LICENSE
$PythonRoot = (& .\.venv\Scripts\python.exe -c "import sys; print(sys.base_prefix)").Trim()
Copy-Item "$PythonRoot\LICENSE.txt" dist\ExileIQ\PYTHON_LICENSE.txt
if (Test-Path "$PythonRoot\LICENSES-incorporated-software.rst") {
    Copy-Item "$PythonRoot\LICENSES-incorporated-software.rst" dist\ExileIQ\PYTHON_LICENSES-incorporated-software.rst
}
Copy-Item vendor\exilelens\LICENSE dist\ExileIQ\EXILELENS_LICENSE
Copy-Item THIRD_PARTY_NOTICES.md dist\ExileIQ\THIRD_PARTY_NOTICES.md
Copy-Item QT_LGPL_COMPLIANCE.txt dist\ExileIQ\QT_LGPL_COMPLIANCE.txt
New-Item -ItemType Directory -Force dist\ExileIQ\third_party_licenses\qt | Out-Null
New-Item -ItemType Directory -Force dist\ExileIQ\third_party_licenses\pyinstaller | Out-Null
Copy-Item vendor\exilelens\packaging\third_party_licenses\qt\* dist\ExileIQ\third_party_licenses\qt\
Copy-Item vendor\exilelens\packaging\third_party_licenses\pyinstaller\COPYING.txt dist\ExileIQ\third_party_licenses\pyinstaller\COPYING.txt
Write-Host "Build complete: dist\ExileIQ\ExileIQ.exe" -ForegroundColor Green
