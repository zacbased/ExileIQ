# ExileIQ architecture (initial)

## Desktop shell
Windows-first Python/PySide6 desktop shell, local-first by default. UI is separated from build parsing and calculation services.

## Core services
- BuildImportService: import supported PoB2 exports and validate provenance.
- BuildSnapshotStore: retain immutable local snapshots and freshness metadata.
- ItemCaptureService: explicit user-triggered item acquisition only.
- ItemNormalizationService: parse item text into typed candidate records.
- ComparisonEngine: adapter to PoB2. Clone baseline state, substitute candidate in compatible slot, calculate and diff outputs.
- VerdictService: upgrade/downgrade/sidegrade/uncertain using measured outputs and guardrails.
- TradeSearchService: generate official trade-site searches; user opens them.
- HistoryStore: SQLite history of comparisons and build snapshots.

## Accuracy model
Persist baseline/candidate inputs, engine version, build snapshot ID, warnings and calculated metrics. Mark uncertain whenever the item cannot be normalized, mechanics are unsupported, slot is ambiguous, or metrics are unavailable. Do not invent a single generic gear score.

## UI surfaces
1. Dashboard: character/build, freshness, equipment slots and gear gaps.
2. Item comparison: verdict, calculated changes, tradeoffs and warnings.
3. Overlay: compact always-on-top result window.
4. Settings: dark/light/system theme, configurable hotkey, capture method and privacy controls.
5. Trade/history: candidates, saved comparisons and search handoff.

## Upstream integration
ExileLens is the leading integration reference and is MIT licensed in the reviewed source. ExileIQ must not copy code until the exact revision and dependencies are audited. Preserve copyright notices and license, document imported files and modifications, and keep attribution visible. Prefer an explicit adapter over an opaque executable integration.
