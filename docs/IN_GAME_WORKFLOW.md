# Account-connected in-game workflow

## Product requirement
The normal player experience must be: connect account once, choose a character, sync with one click, then check items from inside Path of Exile 2. Players must not have to select or maintain a saved PoB2 build, export/import a build for each item, or paste item text manually.

## First-run setup
1. Install and launch ExileIQ.
2. Click **Connect Path of Exile**.
3. ExileIQ opens GGG's official OAuth authorization page. The player signs in there and approves the minimum requested scopes.
4. ExileIQ discovers available PoE2 characters and shows enough information to distinguish them.
5. Player selects a character and clicks **Sync Character**.
6. ExileIQ retrieves the latest supported character snapshot, normalizes it and reports which build fields were available.
7. Player configures a hotkey once.

No GGG password, session cookie or POESESSID is ever entered into ExileIQ.

## Important production dependency
GGG's official developer docs currently say new OAuth application registrations cannot be processed. Until ExileIQ has its own legitimate registered OAuth client, account authorization is a blocked integration. Development may use a mock account provider, but the UI must identify it as demo data. Do not borrow credentials from PoB2 or another application and do not reverse-engineer private endpoints.

## Sync behavior and “live” accuracy
GGG API responses are read-only server-side snapshots, not a continuous live feed. The **Sync Character** button fetches the latest snapshot available at that moment. Show “Last synced” time and snapshot age in the dashboard and overlay. A user-initiated refresh before item checking should be available; optional background refresh must be transparent, rate-limit-aware and never imply instant synchronization.

The exact PoE2 character fields must be validated against the documented API. If equipped items, skills, passives or other fields are missing, mark those fields unavailable and return PARTIAL/UNCERTAIN rather than silently filling gaps. Do not assume PoE1 stash resources exist for PoE2.

## In-game item check
1. Path of Exile 2 is the foreground application.
2. Player hovers an item and presses their configured item-check hotkey.
3. ExileIQ sends one standard Ctrl+C copy command to the game, reads the clipboard once, validates that it is a PoE2 item and avoids retaining unrelated clipboard content.
4. ExileIQ evaluates the candidate against the latest successfully synced character snapshot using the local calculation engine.
5. A compact always-on-top overlay appears with UPGRADE / DOWNGRADE / SIDEGRADE / UNCERTAIN, slot recommendation, key offense/defense deltas, snapshot age and warnings.
6. No game input beyond the single user-triggered item-copy action, item movement, trade purchase or gameplay automation is performed.

## Clipboard safety
- No continuous clipboard monitoring by default.
- No reading clipboard on startup or while idle.
- Only one read per explicit hotkey press.
- Never log raw item text or unrelated clipboard content.
- Show a clear capture indicator and allow the user to disable capture.
- If clipboard access fails or the item is not recognized, show a useful error without reusing stale clipboard contents.

## Engine and safety
- Use a validated local calculation engine; do not approximate verdicts with static stat weights.
- Evaluate candidate in compatible equipment slots and preserve original calculation state.
- Fail closed if temporary equip/restore verification fails.
- Unsupported or partially modeled mechanics produce UNCERTAIN / PARTIAL.
- No game-memory reading, process injection, game-file modification, screen scraping or automated gameplay.
- Follow GGG's current macro and overlay rules. Screen/clipboard/log reads must be disclosed and limited to one read per manual key press.

## Performance
- Keep the calculation worker warm after character sync.
- Cache identical item checks keyed by item hash + character snapshot fingerprint + calculation context.
- Show an immediate “Checking…” overlay; replace it with measured result.
- If a result is not ready within the UI budget, keep a clear pending state and never display a guessed verdict.
