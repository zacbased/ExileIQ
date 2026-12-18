# ExileIQ architecture

## Product requirement: in-game-first
The player configures the saved PoB2 baseline once, then performs item checks from inside PoE2 using a configurable global hotkey. No per-item alt-tab, PoB export, build import or manual item paste. See [IN_GAME_WORKFLOW.md](IN_GAME_WORKFLOW.md).

## Desktop shell
Windows-first Python/PySide6 shell, local-first by default. UI is separated from build parsing, item capture and calculation services.

## Core services
- BuildImportService: one-time selection/import of supported PoB2 exports and validation of provenance.
- BuildSnapshotStore: immutable local snapshots, fingerprints and freshness metadata.
- BuildFreshnessService: detect saved-build changes and clearly flag stale baseline; never claim live-character sync.
- HotkeyService: user-configurable global hotkey, active-game window guard and collision handling.
- ItemCaptureService: on explicit hotkey only, request one normal Ctrl+C item copy from PoE2 and read clipboard once; no continuous clipboard surveillance by default.
- ItemNormalizationService: parse item text into typed candidate records.
- ComparisonEngine: persistent/warm local PoB2 worker; temporarily substitute candidate into compatible slot, calculate and diff outputs, verify state restoration.
- VerdictService: upgrade/downgrade/sidegrade/uncertain using measured outputs and guardrails.
- OverlayService: compact always-on-top result and pending/error states.
- TradeSearchService: generate official trade-site searches; user opens them.
- HistoryStore: SQLite history of comparisons and build snapshots.

## Baseline lifecycle
The saved PoB2 build is the comparison baseline. Select it once. After the player edits and saves the build in PoB2, ExileIQ detects a changed file/fingerprint or asks the player to refresh. The normal item check remains in-game. ExileIQ does not read the live character through game memory.

## Accuracy model
Persist baseline/candidate inputs, engine version, build snapshot ID, warnings and calculated metrics. Mark uncertain whenever the item cannot be normalized, mechanics are unsupported, slot is ambiguous, metrics are unavailable or restoration verification fails. Do not invent a generic gear score.

## UI surfaces
1. Dashboard: character/build, freshness, equipment slots and gear gaps.
2. In-game overlay: hotkey-triggered verdict, key deltas, tradeoffs and warnings.
3. Detailed comparison: full offense, defense, utility, resistances, attributes and slot alternatives.
4. Settings: dark/light/system theme, configurable hotkey, capture consent and privacy controls.
5. Trade/history: candidates, saved comparisons and search handoff.

## Safety and privacy
No game-memory reading, process injection, screen scraping, automated clicks, item movement or gameplay actions. Clipboard is read only after an explicit hotkey press; raw clipboard contents are never logged. Any optional trade-site clipboard watcher must be separately enabled and disclosed.

## Upstream integration
ExileLens is the leading integration reference and is MIT licensed in the reviewed source. Its README documents the foreground-game hotkey and one-shot item copy flow. Audit exact source revision and dependencies before incorporating code. Preserve copyright notices and license, document imported files and modifications, and keep attribution visible.
