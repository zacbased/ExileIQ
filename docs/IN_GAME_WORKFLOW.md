# In-game item workflow

## One-time setup

1. Install Path of Building Community (PoE2).
2. Save an accurate build for the character in PoB2.
3. Select the PoB2 installation folder and saved XML build in ExileIQ.
4. Load the persistent PoB2 worker.
5. Enable the optional Ctrl+Shift+I hotkey.
6. Click **Update Full Build** at the start of a play session, after meaningful character changes, or whenever you want to reinitialize PoB2 calculations. Wait for the confirmation before checking items.

## Normal item check

1. Keep ExileIQ running in the background.
2. In Path of Exile 2, hover the item to inspect.
3. Press Ctrl+Shift+I.
4. ExileIQ verifies PoE2 is the foreground window, sends one Ctrl+C request, waits briefly for the game to update the clipboard, checks the Windows clipboard sequence number, and reads clipboard text once only if it changed.
5. The PoB2 parser recognizes the item and resolves compatible slots.
6. The PoB2 worker temporarily evaluates the candidate in each compatible slot, calculates the build, restores the original state and verifies restoration.
7. The compact overlay displays the verdict and measured metric changes.

No per-item build export/import or game alt-tab is part of the normal flow.

## Build freshness

The selected PoB2 XML is the baseline, not a live character feed. The **Update Full Build** action restarts the local PoB2 worker, re-parses that saved XML even when its file timestamp has not changed, and rebuilds the calculation state. Players must first update and save the character in PoB2 after changes to equipment, gems, passives, weapon sets or configuration. ExileIQ cannot currently pull those changes directly from the running game. A stale or incomplete PoB2 baseline can produce a stale or incomplete comparison.

## Accuracy contract

- PoB2 performs item parsing, slot validation and calculations.
- ExileIQ uses the upstream evaluation quality and verdict pipeline rather than generic static stat weights.
- A candidate is never considered a confirmed upgrade unless the calculation completed and the worker verified that the original build state was restored.
- Unsupported mechanics, partial evidence, ambiguous slot layouts and failed calculations must be presented as UNCERTAIN, UNSUPPORTED or failed.
- The item check must not modify the saved XML file.

## Privacy and game interaction

- Hotkey is user-enabled.
- It only triggers when the Path of Exile game is the foreground window.
- One manual hotkey press causes one Ctrl+C request.
- Clipboard content is read once only after a clipboard change is detected.
- No clipboard polling, game-memory reads, injection, file modification or gameplay automation.
- Raw item text is not written to logs.

## Engine provenance

The PoB2 worker integration is pinned as the ExileLens Git submodule. It is MIT-licensed; see THIRD_PARTY_NOTICES.md. ExileIQ's adapter and UI remain in this repository.
