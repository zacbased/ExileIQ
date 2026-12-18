# ExileIQ architecture

## Product requirement: account-connected, in-game-first
The player authorizes ExileIQ through GGG's official OAuth flow, selects a PoE2 character and syncs it with one click. Item checks then happen in PoE2 using a configurable global hotkey. No saved PoB2 baseline, per-item export/import or manual item paste.

## API feasibility gate
GGG's official developer documentation lists account character resources and OAuth access to private account data, but currently states that it is unable to process new application registrations. This is a production blocker until ExileIQ can obtain its own legitimate OAuth client registration. Do not ship by borrowing another application's client ID/secret, reverse-engineering private endpoints, scraping sessions or asking users for passwords/cookies.

GGG describes API access as read-only snapshots of server-side data, not a continuous live stream. The account integration must therefore expose a timestamped snapshot and refresh action, not claim frame-by-frame live state. Verify actual PoE2 response fields before making them required.

## Desktop shell
Windows-first Python/PySide6 shell, local-first for calculations. UI is separated from authentication, account sync, normalization, item capture and calculation services.

## Core services
- OAuthService: official GGG OAuth authorization-code flow using the registered public desktop client; request minimum required scopes; validate state/PKCE as required by current docs.
- SecureTokenStore: Windows Credential Manager/DPAPI-backed token storage; refresh tokens safely; never log tokens; support disconnect and local-data deletion.
- CharacterDiscoveryService: retrieve the authorized account's PoE2 character list through documented resources and let the user select one.
- CharacterSyncService: fetch a selected character's latest supported server snapshot on demand; parse rate-limit headers, honor Retry-After and avoid unnecessary polling.
- CharacterSnapshotStore: normalized, timestamped snapshots with source, character identity, schema version and field-availability metadata.
- CharacterFreshnessService: show last successful sync and offer one-click refresh; stale/failed snapshots must be clearly identified.
- CharacterNormalizationService: map documented API fields into ExileIQ's internal build model; missing fields remain unknown, never inferred.
- HotkeyService: user-configurable global hotkey, active-game window guard and collision handling.
- ItemCaptureService: on explicit hotkey only, request one normal Ctrl+C item copy from PoE2 and read clipboard once; no continuous clipboard surveillance by default.
- ItemNormalizationService: parse item text into typed candidate records.
- ComparisonEngine: persistent/warm local PoB2 worker; evaluate candidate against the latest normalized character model, temporarily substitute compatible slot and calculate/diff outputs; verify state restoration.
- VerdictService: upgrade/downgrade/sidegrade/uncertain using measured outputs and guardrails.
- OverlayService: compact always-on-top result and pending/error states.
- HistoryStore: SQLite history of comparisons and character snapshots, with sensitive account data minimized.

## Character snapshot lifecycle
1. User clicks Connect Path of Exile and approves access on GGG's official authorization page.
2. ExileIQ discovers the user's PoE2 characters using documented account resources.
3. User selects a character and clicks Sync Character.
4. ExileIQ retrieves the latest supported snapshot, normalizes it, records its timestamp and reports unavailable fields.
5. User can refresh on demand; any optional background refresh must be transparent, rate-limit-aware and configurable.
6. Item comparisons use the latest successful snapshot and display its age. Do not call it real-time if it is a server-side snapshot.

## API availability and fallback
GGG's developer docs currently state that new application registrations cannot be processed. Until ExileIQ receives its own OAuth registration, production account sign-in cannot be enabled. Build an interface/contract and mock provider for development, but clearly label mock data. Do not use undocumented website endpoints, another app's credentials, user session cookies or POESESSID as a workaround.

PoE2 API coverage may omit fields needed for a complete calculation. Track field-level availability and return PARTIAL/UNCERTAIN when the imported snapshot cannot support a trustworthy comparison. Do not assume PoE1 stash endpoints apply to PoE2.

## Accuracy model
Persist snapshot ID/time, source/API schema version, engine version, candidate item and calculated metrics. Mark uncertain whenever required character fields are absent, item normalization is incomplete, mechanics are unsupported, slot is ambiguous, metrics are unavailable or restoration verification fails. Never substitute a generic gear score for missing calculations.

## UI surfaces
1. First-run: Connect Path of Exile, authorization status and privacy explanation.
2. Character dashboard: account characters, selected character, league/class/level where returned, last sync, Sync Character button, field coverage and warnings.
3. In-game overlay: hotkey-triggered verdict, key deltas, snapshot age and warnings.
4. Detailed comparison: offense, defense, utility, resistances, attributes and slot alternatives.
5. Settings: hotkey, sync behavior, capture consent and privacy controls.
6. History: comparisons and timestamped character snapshots.

## Safety, policy and privacy
Follow GGG's current developer docs and terms. Desktop applications using the API must use a public OAuth client. Any screen/clipboard/log data read must be disclosed and limited to one read per manual key press. Any macro must be manually invoked, perform one function and cause no more than one game-interacting action. Do not read game memory, inject into the process, modify game files, automate gameplay or interact with undocumented resources. Secure tokens, minimize retained account data and provide disconnect/delete controls.

GGG non-affiliation notice: “This product isn't affiliated with or endorsed by Grinding Gear Games in any way.”
