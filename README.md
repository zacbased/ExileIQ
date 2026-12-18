# ExileIQ

A polished, Windows-first Path of Exile 2 companion built around fast, trustworthy in-game item comparisons.

**Core promise:** connect your Path of Exile account, choose a character, sync with one click, then inspect items in-game with a hotkey. The default experience is a compact overlay—not a large dashboard and not a saved-PoB-build workflow.

**Current status:** scaffold and product/technical planning. Production GGG OAuth, character sync, the PoB2 calculation engine and in-game capture are not yet implemented. No real upgrade verdicts are currently calculated.

## Product experience
- **In-game first:** a compact overlay shows the verdict and the most important tradeoffs at a glance.
- **Desktop second:** a friendly dashboard handles connection, character selection, sync, detailed comparisons and settings.
- **Progressive disclosure:** beginners see simple, understandable results; advanced details are available when expanded.
- **Optional by design:** secondary features are individually configurable. The default setup stays uncluttered.
- **Trust over guesses:** missing data or unsupported mechanics produce a clear PARTIAL/UNCERTAIN result, never a fabricated score.

## Player workflow
1. Install and launch ExileIQ.
2. Click **Connect Path of Exile** and approve access on GGG's official sign-in page.
3. Choose a character from the available PoE2 character list.
4. Click **Sync Character**. ExileIQ retrieves the latest supported snapshot and builds its local comparison model.
5. Launch/play PoE2, hover an item and press the configured hotkey.
6. Read the compact overlay; expand for detailed stat changes or dismiss it and keep playing.

The player should not need to maintain a saved PoB2 build or export/import a build for every item check.

## Important API availability constraint
GGG's official developer documentation lists account character resources and OAuth-based access to private account data. However, the same documentation currently says GGG is unable to process new application registrations. Production sign-in therefore depends on GGG accepting/registering an ExileIQ OAuth application. Build against documented interfaces and use clearly labeled mock data during development. Never scrape private endpoints, borrow another application's OAuth credentials, or ask users for passwords/session cookies.

Official docs: https://www.pathofexile.com/developer/docs

## What “live” means
GGG API access provides read-only server-side snapshots, not a continuous real-time stream. ExileIQ must show the last successful sync time, offer one-click refresh and never label cached data as instantaneous live state. Verify exactly which fields are available for PoE2; unavailable fields remain unknown. No PoE2 stash API is assumed.

## Design direction
- Modern dark charcoal interface with restrained electric-blue accents.
- Compact, low-distraction, configurable in-game overlay is the primary surface.
- Friendly desktop dashboard is secondary and uses plain-language onboarding.
- Consistent spacing, readable typography, clear empty/loading/error states, keyboard accessibility and scalable layouts.
- Feature toggles for optional modules; users can keep the default experience simple.

See [Product UX specification](docs/PRODUCT_UX_SPEC.md).

## Accuracy, safety & privacy
- Use documented GGG API resources/scopes and respect rate limits and developer policy.
- OAuth approval happens on GGG's official site. Never collect GGG passwords, session cookies or POESESSID.
- Store tokens securely using Windows credential storage; support disconnect/revoke and local-data deletion.
- Never embed private OAuth secrets in the distributed desktop binary.
- Never replace real calculations with generic stat weights.
- Show UNCERTAIN/PARTIAL when mechanics or required character data are incomplete.
- No game-memory reading, process injection, automated gameplay or item movement.
- No continuous clipboard monitoring by default; one explicit clipboard read per hotkey press.
- Never log raw item text, tokens or unrelated clipboard contents.
- Include GGG's required non-affiliation notice in the app and public materials.

## Roadmap
1. Verify documented API coverage for PoE2 and obtain a legitimate ExileIQ OAuth client registration when GGG registration is available.
2. Build the desktop shell, onboarding, settings system and mock account provider.
3. Implement OAuth, secure token storage, character discovery and one-click character snapshot sync.
4. Normalize character data and validate equipment, skills, passives and field coverage.
5. Connect a validated local PoB2 calculation worker and implement trustworthy item comparisons.
6. Implement the global hotkey, safe item capture and compact in-game overlay within GGG's rules.
7. Add optional modules, testing, Windows packaging, accessibility and privacy review.

## Upstream research
[ExileLens](https://github.com/arewoz/ExileLens) is an MIT-licensed reference project for one-shot in-game item capture. Study its workflow and preserve required notices if any code is incorporated. No upstream source is currently copied into this repository.

ExileIQ is an independent fan project and is not affiliated with or endorsed by Grinding Gear Games or Path of Building.
