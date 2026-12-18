# Third-party notices

## ExileLens PoB2 evaluation engine

ExileIQ links the [ExileLens](https://github.com/arewoz/ExileLens) source repository as a Git submodule at vendor/exilelens, pinned to commit bdb210ed197a67c849d5898bb6c8e068abebddf1.

ExileLens is distributed under the MIT License. Its copyright and permission notice are preserved in vendor/exilelens/LICENSE and are copied into the Windows package as EXILELENS_LICENSE. ExileIQ uses its persistent Path of Building 2 worker and item-evaluation interfaces; ExileIQ-specific UI, capture workflow and integration code remain in this repository.

## Qt for Python / PySide6 and Qt

The desktop UI uses PySide6 6.11.2 and Qt 6.11.2 under the GNU Lesser General Public License version 3 (LGPL-3.0-only). The Windows package is a PyInstaller one-folder build: Qt and PySide6 libraries remain separate files under the application’s _internal folder and are not modified by ExileIQ.

The corresponding LGPL text and Qt third-party attributions are included in third_party_licenses/qt. The Qt source is available from the official Qt 6.11.2 source archives:
- Qt Base: https://download.qt.io/official_releases/qt/6.11/6.11.2/submodules/qtbase-everywhere-src-6.11.2.tar.xz
- Qt for Python / PySide6: https://download.qt.io/official_releases/QtForPython/pyside6/PySide6-6.11.2-src/pyside-setup-everywhere-src-6.11.2.tar.xz

Users may replace the separate LGPL libraries with interface-compatible versions as permitted by the LGPL. ExileIQ does not modify Qt or PySide6.

## pynput

ExileIQ uses pynput 1.8.2 for the opt-in Windows global hotkey and one manually triggered key chord. pynput is distributed under LGPL-3.0. The LGPL license text is included in third_party_licenses/qt/LGPL-3.0.txt; upstream source: https://github.com/moses-palmer/pynput.

## PyInstaller

PyInstaller 6.22.2 is used to create the Windows one-folder build. PyInstaller is distributed under GPL-2.0-or-later with the bootloader exception. Its license notice is included in third_party_licenses/pyinstaller/COPYING.txt.

## Python runtime

The Windows one-folder build includes the CPython 3.11 runtime under the Python Software Foundation License. The corresponding Python license and incorporated-software notices are copied into the Windows package as PYTHON_LICENSE.txt and PYTHON_LICENSES-incorporated-software.rst.

## Path of Building Community (PoE2)

Users install Path of Building Community (PoE2) separately. ExileIQ does not redistribute PoB2 or Grinding Gear Games game assets. The local PoB2 installation is invoked as a separate calculation worker.

## Grinding Gear Games notice

ExileIQ is an independent fan project. “This product isn't affiliated with or endorsed by Grinding Gear Games in any way.”
