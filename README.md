# ExileIQ

Build-aware Path of Exile 2 companion for Windows.

**Current status:** initial project scaffold and integration planning. The PoB2 calculation engine is not yet wired in; the app must never report a calculated upgrade without a real engine result.

## Product direction
- Windows desktop app, dark/light themes, configurable global hotkey.
- PoB2 saved-build import and explicit build-freshness status.
- Build-specific item verdicts: upgrade / downgrade / sidegrade / uncertain.
- Transparent offensive, defensive, resistance, attribute, Spirit and utility deltas.
- Local item history, gear-slot analysis, trade-search handoff and build snapshots.

## Accuracy & privacy
- Never replace PoB2 calculations with generic stat weights.
- Show UNCERTAIN when mechanics are partial or unsupported.
- Show source build, saved timestamp and sync status.
- No game-memory reading, injection or automated gameplay.
- Item capture must be explicit and user-controlled; no background clipboard surveillance.

## Roadmap
1. Desktop shell, settings, local profile and PoB2 build importer.
2. Validated PoB2 calculation integration and item comparison.
3. Configurable hotkey and explicit item capture workflow.
4. Trade-search handoff, history, gear-gap and build analysis.
5. Windows packaging, release checksums, tests and privacy review.

## Upstream research
[ExileLens](https://github.com/arewoz/ExileLens) is an MIT-licensed reference project with PoB2-backed item checks, configurable shortcuts and uncertainty handling. Its code has not been copied into this repository. Any later integration must preserve its notices and license, record the exact source commit and document modifications.

ExileIQ is an independent fan project and is not affiliated with Grinding Gear Games or Path of Building.
