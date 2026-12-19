# ExileIQ — quick setup

## What you need

- Windows 10 or 11, 64-bit.
- Path of Building Community (PoE2), installed separately from its official project.
- Git for Windows.
- Python 3.11 or newer.

## 1. Download ExileIQ

Open PowerShell and run:

    git clone --recurse-submodules https://github.com/zacbased/ExileIQ.git
    cd ExileIQ

The --recurse-submodules option is required. It downloads the pinned PoB2 evaluation integration from the ExileLens MIT-licensed project. A normal GitHub ZIP does not contain submodule contents.

## 2. Install and launch

    py -3.11 -m venv .venv
    .\.venv\Scripts\Activate.ps1
    python -m pip install --upgrade pip
    python -m pip install -e ".[dev]"
    exileiq

If PowerShell blocks activation, run this in the current terminal, then activate again:

    Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
    .\.venv\Scripts\Activate.ps1

## 3. Connect a Maxroll PoB2 share (one time)

1. Make sure Path of Building Community (PoE2) is installed and updated.
2. ExileIQ normally detects the PoB2 installation. If it does not, choose the main **Path of Building Community (PoE2)** folder (not its `Classes` subfolder).
3. Paste a Maxroll PoB2 share URL such as `https://maxroll.gg/poe2/pob/4w7iom02` into the Maxroll field.
4. Click **Import Maxroll Build**. ExileIQ downloads the share code, validates and decodes its compressed PoB XML, and saves a local XML copy in its app data folder.
5. ExileIQ loads the calculation engine using that imported build. Wait for **READY**.
6. The advanced **Choose saved PoB2 build (.xml)** option remains available for local XML files.
7. Whenever you start playing, change gear, level up, update skills/passives, or want to recalculate, click **Update Full Build**.

The `.build` file used by PoE2's in-game Build Planner is a different format and is not a PoB calculation baseline. ExileIQ does not silently rename it to XML. Use a Maxroll PoB share link or a genuine PoB2 XML export for now.

ExileIQ remembers both paths. The first PoB2 engine startup can take longer because it loads PoB2's data and calculations into a persistent local worker.

**Keep your PoB2 build accurate.** The button refreshes the saved build you selected; it does not pull your live character directly from Path of Exile 2. After changing gear, skills, passives, weapon set or configuration, first update and save the character in PoB2, then click **Update Full Build** in ExileIQ. You do not need to export/import for each candidate item.

## 4. Enable in-game item checks

1. Open **Settings** in ExileIQ.
2. Enable **Global item-check hotkey (Ctrl+Shift+I)**.
3. Leave ExileIQ running.
4. Launch Path of Exile 2.
5. Hover an item and press **Ctrl+Shift+I**.
6. Read the compact overlay. Your game stays in the foreground.

The hotkey is opt-in and Windows-only. It sends one Ctrl+C request to the foreground game and reads clipboard text once only if the clipboard changed. It does not continuously monitor the clipboard.

## 5. Run tests (optional)

With the virtual environment active:

    pytest

## Troubleshooting

- **PoB2 folder not found:** use **Choose PoB2 folder** and select the actual installation directory, not the desktop shortcut.
- **Maxroll import fails:** confirm the link is a PoB share URL in the `/poe2/pob/<id>` format and try again. A Maxroll in-game planner `.build` download is not the same as a PoB share.
- **Local build file:** use the advanced XML picker to select a genuine PoB2 XML file.
- **Engine fails to start:** update PoB2, verify you selected its PoE2 edition, and check that the pinned ExileLens submodule exists under vendor/exilelens.
- **Item is unsupported or uncertain:** PoB2 may not support the item/mechanic or the selected build may be incomplete. ExileIQ intentionally does not guess.
- **No item copied:** make sure Path of Exile 2 is the foreground window and your cursor is over an item when you press the hotkey.
- **Build changed:** save the current build in PoB2. ExileIQ refreshes from the selected XML file; it does not read your live character from game memory.

## Important notice

ExileIQ is an independent fan project. This product isn't affiliated with or endorsed by Grinding Gear Games in any way.
