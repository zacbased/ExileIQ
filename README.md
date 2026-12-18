# ExileIQ

Build-aware, in-game-first Path of Exile 2 companion for Windows.

**Core promise:** connect your Path of Exile account once, sync a character with one click, then inspect items in-game with a hotkey. Players should not have to maintain a saved PoB2 build or export/import a build for every item check.

**Current status:** project scaffold and integration planning. The real GGG account connection, live character synchronization, PoB2 calculation engine and in-game hotkey capture are not yet connected; no actual upgrade verdicts are calculated yet.

## Player workflow
1. Install and launch ExileIQ.
2. Click **Connect Path of Exile** and approve the requested access on the official GGG sign-in page.
3. Choose a character from the account's PoE2 character list.
4. Click **Sync Character**. ExileIQ retrieves the latest character snapshot available through the supported API and builds its local comparison model automatically.
5. In PoE2, hover an item and press the configured hotkey.
6. ExileIQ captures the item through the permitted one-shot item-copy interaction, evaluates it locally, and shows the result in an always-on-top overlay.

The intended experience is one-click sync and background processing after authorization—not a saved PoB2 file workflow.

## Important API availability constraint
GGG's official developer documentation lists account character resources and OAuth-based access to private account data. However, the same documentation currently says GGG is **unable to process new application registrations**. ExileIQ therefore cannot promise that new users can connect accounts until GGG accepts/registers an ExileIQ OAuth application. We will build the integration against the documented API, keep authentication behind an adapter, and use a clearly labeled development/mock provider until legitimate production credentials are available. We will not scrape private endpoints, reuse another application's OAuth credentials, or ask users for their passwords/session cookies.

Official docs: https://www.pathofexile.com/developer/docs

## What “live” means
GGG's API provides read-only snapshots, not a continuous real-time stream. ExileIQ will fetch the latest supported character snapshot on demand (and may offer a transparent refresh cadence subject to GGG rate limits). The UI must show the last successful sync time and never describe a cached snapshot as instant live state. A player can click **Sync Character** to refresh before evaluating gear.

The official API's PoE2 coverage is limited. ExileIQ must verify which fields are returned for PoE2 characters and mark unavailable data as unknown rather than inventing it. No PoE2 stash API is assumed.

## Accuracy & privacy
- Use only documented GGG API resources and scopes; respect OAuth, rate limits and developer policy.
- OAuth approval happens on GGG's official site. Never collect GGG passwords, session cookies or POESESSID.
- Store tokens securely using Windows credential storage; support disconnect/revoke and clear local account data.
- Never embed private OAuth secrets in the distributed desktop binary.
- Never replace real calculations with generic stat weights.
- Show UNCERTAIN when mechanics or required character data are partial or unsupported.
- No game-memory reading, process injection, automated gameplay or item movement.
- No continuous clipboard monitoring by default; one explicit clipboard read per hotkey press.
- Never log raw item text, tokens or unrelated clipboard contents.
- Include GGG's required non-affiliation notice in the app and public materials.

## Roadmap
1. Verify official API resource coverage for PoE2 and establish a legitimate ExileIQ OAuth client when GGG registration is available.
2. Implement OAuth authorization, secure token storage, character discovery and one-click character snapshot sync (with a mock provider for development).
3. Normalize character data and validate which equipment, skills and passive fields are available.
4. Connect a validated local PoB2 calculation worker to the normalized character model.
5. Implement in-game global hotkey, safe item capture and overlay within GGG's overlay/macro rules.
6. Add sync freshness, rate-limit-aware refresh, history, Windows packaging, tests and privacy review.

## Upstream research
[ExileLens](https://github.com/arewoz/ExileLens) is an MIT-licensed reference project for one-shot in-game item capture. ExileIQ will study its workflow and preserve required notices if any code is incorporated. No upstream source is currently copied into this repository.

ExileIQ is an independent fan project and is not affiliated with or endorsed by Grinding Gear Games or Path of Building.
