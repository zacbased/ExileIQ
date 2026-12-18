# Account-connected in-game workflow

## Product requirement
Connect account once, select a character, sync with one click, then check items from inside PoE2. The primary experience is a compact overlay. The desktop dashboard is secondary and handles setup and deeper analysis. Players do not maintain a saved PoB2 build or export/import a build for every item.

## First-run setup
1. Install and launch ExileIQ.
2. Click Connect Path of Exile.
3. ExileIQ opens GGG's official OAuth authorization page; the player signs in there and approves minimum requested scopes.
4. ExileIQ discovers available PoE2 characters and shows enough information to distinguish them.
5. Player selects a character and clicks Sync Character.
6. ExileIQ retrieves the latest supported snapshot, normalizes it and reports field coverage.
7. Player accepts or configures the hotkey. Optional features remain at sensible defaults and can be changed later in Settings.

No GGG password, session cookie or POESESSID is ever entered into ExileIQ.

## Important production dependency
GGG's official developer docs currently say new OAuth application registrations cannot be processed. Until ExileIQ has its own legitimate registered OAuth client, production authorization is blocked. Development may use a mock provider, but all demo data and demo verdicts must be unmistakably labeled. Do not borrow credentials or reverse-engineer private endpoints.

## Sync behavior and “live” accuracy
GGG API responses are read-only server-side snapshots, not a continuous live feed. Sync Character fetches the latest available snapshot. Show Last synced and snapshot age in dashboard and overlay. Offer manual refresh and optional transparent, rate-limit-aware background refresh. Do not imply instantaneous synchronization.

Validate exact PoE2 fields against documented API. Missing equipped items, skills, passives or other required fields remain unavailable and cause PARTIAL/UNCERTAIN results. Do not assume PoE1 stash resources exist for PoE2.

## In-game item check
1. PoE2 is the foreground application.
2. Player hovers an item and presses the configured hotkey.
3. ExileIQ performs one user-triggered standard Ctrl+C item copy and reads the clipboard once.
4. ExileIQ validates the candidate and evaluates it against the latest successful character snapshot using the local calculation engine.
5. A compact always-on-top overlay appears with verdict, candidate/slot, key deltas, snapshot age and any relevant warning.
6. Player may expand for full details or dismiss and continue playing.

The overlay must remain compact by default, avoid stealing focus and never block essential game controls. No item movement, trade purchase or gameplay automation occurs.

## Optional features
Advanced details, background refresh, trade lookup/handoff, sounds, startup behavior, pinning, detailed overlay mode and other secondary capabilities are individually configurable. They are not forced into first-run setup. Core privacy, capture consent, freshness indicators and honest uncertainty cannot be disabled.

## Clipboard safety
- No continuous clipboard monitoring by default.
- No clipboard read on startup or while idle.
- One read per explicit hotkey press.
- Never log raw item text or unrelated clipboard contents.
- Show capture feedback and allow the user to disable capture.
- If capture fails, show an actionable error; never reuse stale clipboard contents.

## Engine and safety
- Use validated local calculations; no static stat-weight approximation.
- Evaluate compatible slots and verify calculation state restoration.
- Unsupported mechanics or incomplete character data produce UNCERTAIN/PARTIAL.
- No game-memory reading, process injection, game-file modification, screen scraping or automated gameplay.
- Follow GGG's current macro and overlay rules. All game-interacting actions must be explicitly user initiated.

## Performance
- Keep the calculation worker warm after character sync.
- Cache by item hash + character snapshot fingerprint + calculation context.
- Show Checking immediately and replace it with measured result.
- If calculation is delayed, show pending state; never display a guessed verdict.
