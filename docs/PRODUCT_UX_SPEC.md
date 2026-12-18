# ExileIQ product UX specification

## Product personality
ExileIQ should feel like a polished gaming utility: confident, quick, friendly and technically trustworthy. It must not feel like an enterprise admin console or a cluttered ARPG spreadsheet.

## Experience hierarchy
1. **Primary: in-game item comparison.** The overlay is compact, glanceable and low-distraction. Players should understand the result in a couple of seconds and return to the game.
2. **Secondary: desktop dashboard.** Used for initial setup, account authorization, character selection, sync, configuration and deeper analysis.
3. **Tertiary: advanced analysis.** Detailed stat breakdowns, gear planning, history and optional modules live behind deliberate expansion rather than crowding the default UI.

## Visual direction
- Dark charcoal surfaces, restrained electric-blue accent, neutral text and clear semantic status colors.
- Strong typography hierarchy, generous spacing, consistent iconography and subtle motion only when it improves feedback.
- Avoid excessive gradients, glowing borders, tiny text, dense tables on the default screen and ornamental fantasy clutter.
- Provide light theme as an optional setting if it can be maintained consistently.
- Respect Windows display scaling, high-DPI screens and keyboard navigation.

## In-game overlay: default composition
The default overlay should show:
- Verdict: UPGRADE / DOWNGRADE / SIDEGRADE / UNCERTAIN.
- Candidate item name and suggested slot.
- Two or three highest-impact stat changes, chosen from measured calculation results.
- Character snapshot age and a small confidence/data warning when relevant.
- Expand details and dismiss controls.

Do not display a giant stat sheet by default. Advanced comparison reveals full offense, defense, utility, resistances, attributes, requirements, slot alternatives and warnings. The overlay should support adjustable position, scale, opacity and compact/detailed modes. It must never steal focus or block essential game controls.

## Desktop dashboard
The home screen should answer three questions immediately:
1. Is ExileIQ connected?
2. Which character is selected, and when was it last synced?
3. Is item comparison ready?

Use a simple setup progression:
- Connect Path of Exile (official OAuth browser approval).
- Select a character.
- Sync character.
- Configure or accept the default hotkey.
- Test with clearly labeled sample/demo data if production API access is not yet available.

Use clear empty, loading, success, stale, offline, permission-denied and error states. Provide useful recovery actions rather than raw stack traces.

## Optional features and settings
Every optional feature should have a plain-language description, a clear on/off control and a sensible default. Do not require users to configure every feature during first run. Group controls into Basic and Advanced settings.

Proposed optional features/defaults:
- Automatic refresh on app launch: ON.
- Periodic background refresh: OFF until freshness and rate-limit behavior are validated; later user-configurable.
- Refresh before each item comparison: OFF by default; offer a one-click refresh when the snapshot is stale. Do not add API latency to every hotkey press.
- Detailed overlay mode: OFF (compact default).
- Show secondary stat categories in overlay: OFF; available in expanded details.
- Comparison history: ON, stored locally; user can disable and clear it.
- Build health panel: ON in dashboard; not shown in compact overlay.
- Resistance/attribute/requirement warnings: ON when supported and relevant.
- Trade price lookup: OFF; optional module requiring separate implementation and clear data-source disclosure.
- Trade-site handoff: OFF; open a search only on explicit user action.
- Sound notifications: OFF.
- Start with Windows: OFF.
- Launch minimized to tray: OFF.
- Light theme: optional; dark theme default.
- Overlay pin/always-visible mode: OFF.
- Advanced debug logging: OFF; never include tokens or raw clipboard item text.

Core safety, consent, clear sync freshness and honest uncertainty behavior cannot be disabled.

## Accessibility and usability
- Never rely on color alone to communicate a verdict; pair colors with text and icons.
- Provide readable contrast, scalable text and sensible minimum sizes.
- All dashboard controls should be keyboard accessible with visible focus.
- Tooltips explain technical terms without overwhelming beginners.
- Use progressive disclosure: simple summary first, detailed mechanics on demand.
- Make destructive actions (disconnect account, clear history/data) explicit and confirmable.
- Never silently enable background monitoring or optional data collection.

## Interaction and performance
- Hotkey immediately displays a lightweight “Checking…” state.
- Keep the calculation worker warm and cache by item hash + character snapshot fingerprint + calculation context.
- Never show a guessed verdict to meet a UI timing target.
- If a result is not ready, show a clear pending state and then update it.
- Overlay should be dismissible and should not interrupt gameplay.

## Release acceptance criteria
- A first-time user can understand the setup without reading technical documentation.
- Once connected and configured, a player can check an item without leaving the game.
- The default overlay is compact and readable at common game resolutions.
- Optional features can be enabled/disabled independently.
- The UI accurately shows snapshot age and missing-data warnings.
- No mock data can be mistaken for a real connected character or actual item verdict.
- Errors explain what happened and what the user can do next.
