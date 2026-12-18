# ExileIQ architecture

## Product priorities
1. Compact, fast, trustworthy in-game item comparison.
2. Friendly desktop dashboard for onboarding, account/character management, sync and detailed analysis.
3. Optional advanced capabilities behind explicit settings toggles.

The player connects a GGG account, selects a PoE2 character and syncs it with one click. Item checks happen in PoE2 with a configurable hotkey. No saved PoB2 baseline, per-item export/import or manual item paste.

## API feasibility gate
GGG's official developer documentation lists account character resources and OAuth access to private account data, but currently states it is unable to process new application registrations. This blocks production OAuth until ExileIQ obtains its own legitimate client registration. Never borrow another application's credentials, reverse-engineer private endpoints, scrape sessions or request user passwords/cookies.

GGG API responses are read-only server-side snapshots, not a continuous live stream. Expose a timestamped snapshot and refresh action, not frame-by-frame live state. Validate actual PoE2 response fields before making them required.

## Application layers
- **Presentation:** PySide6 desktop dashboard, compact always-on-top overlay, onboarding, settings and accessible UI components.
- **Account/data:** OAuth adapter, secure token storage, character discovery, sync, snapshot storage and freshness.
- **Domain/intelligence:** character normalization, item parsing, PoB2 calculation worker, comparison, verdict and confidence.
- **Platform integration:** global hotkey, foreground-game detection, one-shot clipboard item capture and Windows packaging.

Keep these layers behind stable interfaces so an API/provider or UI change does not require rewriting the comparison domain.

## Core services
- OAuthService: official GGG OAuth flow using ExileIQ's registered public desktop client; request minimum scopes and validate state/PKCE per current docs.
- SecureTokenStore: Windows Credential Manager/DPAPI-backed token storage; refresh safely; never log tokens; support disconnect and local-data deletion.
- CharacterDiscoveryService: retrieve authorized account's PoE2 characters through documented resources.
- CharacterSyncService: fetch selected character's latest supported server snapshot; honor rate limits and Retry-After.
- CharacterSnapshotStore: normalized, timestamped snapshots with source, character identity, schema version and field-availability metadata.
- CharacterFreshnessService: show last sync and offer one-click refresh; stale/failed snapshots must be clear.
- CharacterNormalizationService: map documented API fields into ExileIQ's internal build model; missing fields remain unknown.
- FeatureSettingsService: typed, validated settings with safe defaults; each optional module can be enabled/disabled independently.
- HotkeyService: configurable global hotkey, active-game window guard and collision handling.
- ItemCaptureService: on explicit hotkey only, request one normal Ctrl+C item copy from PoE2 and read clipboard once; no continuous clipboard surveillance by default.
- ItemNormalizationService: parse item text into typed candidate records.
- ComparisonEngine: persistent/warm local PoB2 worker; evaluate candidate against latest normalized character model, test compatible slots, calculate/diff outputs and verify state restoration.
- VerdictService: UPGRADE / DOWNGRADE / SIDEGRADE / UNCERTAIN with measured deltas and confidence reasons.
- OverlayService: compact result, checking state, timeout/error state, pin/dismiss and expand-to-details behavior.
- HistoryStore: SQLite comparison history and character snapshots with sensitive account data minimized.

## Character snapshot lifecycle
1. User chooses Connect Path of Exile and approves access on GGG's official authorization page.
2. ExileIQ discovers authorized PoE2 characters through documented resources.
3. User selects a character and clicks Sync Character.
4. ExileIQ retrieves the latest supported snapshot, normalizes it and records timestamp and field coverage.
5. User can refresh on demand; optional background refresh is transparent, rate-limit-aware and configurable.
6. Item checks use the latest successful snapshot and show its age. Never describe it as continuous live state.

## API availability and fallback
GGG's developer docs currently state new application registrations cannot be processed. Until ExileIQ receives its own OAuth registration, production account sign-in is blocked. Use a clearly labeled mock provider for development. Do not use undocumented endpoints, another application's credentials, user session cookies or POESESSID.

PoE2 API coverage may omit fields needed for complete calculations. Track field-level availability and return PARTIAL/UNCERTAIN when the snapshot cannot support a trustworthy comparison. Do not assume PoE1 stash resources apply to PoE2.

## UI composition
- **In-game overlay (primary):** compact verdict, item/slot identity, two or three highest-impact deltas, snapshot age/confidence indicator and expand/dismiss controls. Avoid a full dashboard in the game view.
- **Expanded comparison:** offense, defense, utility, resistances, attributes, requirements, slot alternatives and calculation warnings.
- **Desktop dashboard (secondary):** connection status, selected character, last sync, equipment overview, build health and recent comparisons.
- **Settings:** hotkey, overlay appearance, sync cadence, privacy and individually configurable optional modules.
- **Onboarding:** short steps, plain language, progress indication and recovery guidance.

## Feature toggles and defaults
Optional features must be independently controlled and described in plain language. The core item capture, accurate comparison, clear sync status and privacy protections are not optional. See PRODUCT_UX_SPEC.md for the proposed feature inventory and defaults. Do not put every option in the initial onboarding wizard; use sensible defaults and an Advanced Settings area.

## Accuracy model
Persist snapshot ID/time, source/API schema version, engine version, candidate item and calculated metrics. Mark uncertain when required fields are absent, item parsing is incomplete, mechanics unsupported, slot ambiguous, metrics unavailable or state restoration fails. Never substitute a generic gear score for missing calculations.

## Safety, policy and privacy
Follow GGG's current developer docs and terms. Use a public OAuth client. Disclose and limit screen/clipboard/log reads to user-initiated actions. Any macro must be manually invoked, perform one function and cause no more than one game-interacting action. Do not read game memory, inject into the process, modify game files, automate gameplay or interact with undocumented resources. Secure tokens, minimize retained account data and provide disconnect/delete controls.

GGG non-affiliation notice: “This product isn't affiliated with or endorsed by Grinding Gear Games in any way.”
