# ExileIQ — quick setup

## Current development build

This repository is an early development build. The desktop shell, demo character sync, item-text parser, and opt-in one-shot hotkey/overlay foundation are present. Real GGG account sign-in, full live character sync, and the PoB2-compatible calculation engine are not yet available. The app must not be used to make actual gear decisions yet.

## 1. Install prerequisites

- Windows 10 or 11, 64-bit.
- Python 3.11 or newer from https://www.python.org/downloads/windows/
- During Python setup, enable **Add Python to PATH**.

## 2. Download ExileIQ

1. Open https://github.com/zacbased/ExileIQ
2. Select **Code → Download ZIP**.
3. Extract the ZIP to a normal folder, such as `C:\Games\ExileIQ`.

## 3. Install and launch

Open PowerShell in the extracted folder and run:

```powershell
py -3.11 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
python -m pip install -e ".[dev]"
exileiq
```

If PowerShell blocks activation, run this for the current terminal only, then activate again:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.\.venv\Scripts\Activate.ps1
```

## 4. Try the demo

1. In ExileIQ, choose **Load demo characters**.
2. Open the **Character** page.
3. Choose a sample character and select **Sync selected character**.
4. The dashboard shows the sample profile and which data fields are unavailable.

Demo profiles are not connected to your Path of Exile account. They cannot produce real upgrade verdicts.

## 5. Try the item capture prototype (optional)

1. Open **Settings**.
2. Enable **Global item-check hotkey (Ctrl+Shift+I)**.
3. Launch Path of Exile 2 and hover an item.
4. Press **Ctrl+Shift+I**.
5. ExileIQ sends one Ctrl+C request to the foreground game and reads the clipboard once.
6. The overlay displays the parsed item and an **UNCERTAIN** result until the real calculation engine is integrated.

The hotkey is opt-in and Windows-only. It does not read game memory, watch the clipboard continuously, move items, or automate gameplay. Disable it in Settings whenever you want.

## 6. Run tests

With the virtual environment active:

```powershell
pytest
```

## Account connection status

GGG's developer documentation currently says it is unable to process new application registrations. ExileIQ cannot enable official account sign-in until it receives its own legitimate OAuth client registration. Do not enter your GGG password, session cookie, or POESESSID into ExileIQ.

Official documentation: https://www.pathofexile.com/developer/docs

## Troubleshooting

- **Python command not found:** reinstall Python and enable Add Python to PATH.
- **Hotkey unavailable:** confirm you're on Windows and that dependencies installed successfully.
- **Item not recognized:** make sure the game is the foreground window and hover a real item before pressing the hotkey.
- **No upgrade verdict:** expected in this development build. The comparison engine deliberately reports UNCERTAIN until it can calculate real PoE2 mechanics.
- **GGG sign-in unavailable:** this is currently an upstream application-registration limitation, not a problem with your account.

## Important notice

ExileIQ is an independent fan project. This product isn't affiliated with or endorsed by Grinding Gear Games in any way.
