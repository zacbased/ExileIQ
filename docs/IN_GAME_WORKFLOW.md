# In-game-first interaction contract

## Product requirement
The normal player workflow must remain inside Path of Exile 2. A player must not have to alt-tab to Path of Building, export a new build, import it into ExileIQ, or paste item text for every item check.

## First-run setup (one-time / occasional)
1. Install ExileIQ and Path of Building Community for PoE2.
2. Select the existing saved PoB2 build once as the comparison baseline.
3. ExileIQ stores a local build snapshot, its source path, fingerprint, engine version and last-sync time.
4. Player chooses a global hotkey in ExileIQ settings.

The build is not re-imported for every item. It is refreshed only when the player changes their build in PoB2, or when ExileIQ detects that the selected saved build has changed. Any automatic refresh must be opt-in, visible and local.

## In-game item check
1. Path of Exile 2 is the foreground application.
2. Player hovers an item and presses their configured item-check hotkey.
3. ExileIQ sends one standard Ctrl+C copy command to the game (same user-triggered interaction used by ExileLens), reads the clipboard once, validates that it is a PoE2 item and immediately restores/does not retain unrelated clipboard content where technically possible.
4. ExileIQ evaluates the candidate against the locally loaded saved-build snapshot using the PoB2 calculation worker.
5. A compact always-on-top overlay appears with UPGRADE / DOWNGRADE / SIDEGRADE / UNCERTAIN, slot recommendation, key offense/defense deltas and warnings.
6. Player dismisses the overlay or leaves it visible; no game input, item movement, trade purchase or gameplay automation is performed.

## Clipboard safety
- No continuous clipboard monitoring by default.
- No reading clipboard on startup or while idle.
- Only one read per explicit hotkey press.
- Never log raw item text or unrelated clipboard content.
- Show a clear capture indicator and allow the user to disable capture.
- If clipboard access fails or the item is not recognized, show a useful error without reusing stale clipboard contents.
- If supporting trade-site "Copy Item", make it a separate explicitly enabled option.

## Build freshness
ExileIQ compares against the saved PoB2 build, not the live game character. The overlay and dashboard must show the baseline name and last-sync time. If the saved build changes, mark the baseline stale and offer a one-click local refresh. Do not claim live-character synchronization. A future optional watcher may detect a PoB2 save, but must never silently claim the in-game character was read.

## Engine and safety
- Use the PoB2 calculation engine locally; do not approximate a PoB verdict with static stat weights.
- Evaluate the candidate in compatible equipment slots and preserve the original build state.
- Fail closed if temporary equip/restore verification fails.
- Unsupported or partially modeled mechanics produce UNCERTAIN / PARTIAL.
- No game-memory reading, process injection, screen scraping, automated clicks or gameplay actions.
- Do not interfere with anti-cheat or game protections. Use only the normal item-copy mechanism and a user-configured global hotkey.

## Performance
- Keep the PoB worker warm after a build is loaded.
- Cache identical item checks keyed by item hash + build fingerprint + calculation context.
- Show an immediate "Checking…" overlay; replace it with the measured result.
- If a result is not ready within the UI budget, keep a clear pending state and never display a guessed verdict.
