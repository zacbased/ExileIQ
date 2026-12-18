# ExileIQ

Build-aware, in-game-first Path of Exile 2 companion for Windows.

**Core promise:** configure your build once, then inspect items in-game with a hotkey. Players should not have to leave PoE2 or export/import a build for every item check.

**Current status:** project scaffold and integration planning. The real PoB2 calculation engine and live hotkey capture are not yet connected; no actual upgrade verdicts are calculated yet.

## Player workflow
1. One-time setup: select the saved PoB2 build and configure a hotkey.
2. In PoE2: hover an item and press the hotkey.
3. ExileIQ copies the hovered item using the normal game item-copy mechanism, reads it once, and evaluates it locally.
4. An always-on-top overlay displays UPGRADE / DOWNGRADE / SIDEGRADE / UNCERTAIN with measured offense, defense and utility deltas.

No alt-tabbing to PoB2, and no build export/import for each item. See [In-game workflow](docs/IN_GAME_WORKFLOW.md).

## Build freshness (important)
ExileIQ uses the saved PoB2 build as its calculation baseline; it does **not** read the live character from game memory. Select the baseline once. When the player changes their build in PoB2, ExileIQ must detect or clearly indicate the saved build is stale and provide a quick refresh. The item-check loop itself stays in-game.

## Product direction
- Windows desktop app, dark/light themes, configurable global hotkey.
- Local PoB2 calculation worker with a warm session.
- Build-specific item verdicts and transparent stat deltas.
- Equipment slot alternatives, resistance/attribute/Spirit guardrails.
- Local item history, gear-slot analysis, trade-search handoff and build snapshots.

## Accuracy & privacy
- Never replace PoB2 calculations with generic stat weights.
- Show UNCERTAIN when mechanics are partial or unsupported.
- Verify temporary equipment changes are restored before trusting results.
- No game-memory reading, injection or automated gameplay.
- No continuous clipboard monitoring by default; one explicit clipboard read per hotkey press.
- Never log raw item text or unrelated clipboard contents.

## Roadmap
1. Desktop shell, settings, local profile and one-time PoB2 baseline selection.
2. Validated warm PoB2 calculation worker and item comparison.
3. In-game global hotkey, safe item capture and overlay.
4. Build freshness detection, trade-search handoff, history and gear analysis.
5. Windows packaging, release checksums, tests and privacy review.

## Upstream research
[ExileLens](https://github.com/arewoz/ExileLens) is an MIT-licensed reference project. Its documented workflow already demonstrates a foreground-game hotkey, one Ctrl+C request to the game, one clipboard read, and a PoB2-backed local item check. ExileIQ will study this implementation and preserve required notices if any code is incorporated. No upstream source is currently copied into this repository.

ExileIQ is an independent fan project and is not affiliated with Grinding Gear Games or Path of Building.
