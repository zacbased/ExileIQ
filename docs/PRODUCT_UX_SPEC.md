# ExileIQ product UX specification

## Product personality
A polished gaming utility: confident, quick, friendly and technically trustworthy. It should not feel like an enterprise admin console or a dense ARPG spreadsheet.

## Experience hierarchy
1. **Primary: in-game item comparison.** Compact, glanceable, low-distraction overlay.
2. **Secondary: desktop setup.** Select the PoB2 installation and saved build once, load the calculation engine, configure the hotkey.
3. **Tertiary: advanced analysis.** Detailed measured stat changes, slot alternatives and warnings can be added after the core flow is reliable.

## Visual direction
- Dark charcoal surfaces, restrained electric-blue accent, neutral text and clear semantic status colors.
- Strong typography, generous spacing and subtle motion only when it improves feedback.
- Avoid excessive gradients, glowing borders, tiny text and ornamental fantasy clutter.
- Respect Windows display scaling, high-DPI screens and keyboard navigation.

## First-run setup

Keep setup to three actions:
1. Select or confirm the local Path of Building Community (PoE2) installation.
2. Select one saved PoB2 XML build.
3. Load the calculation engine and wait for READY.

The app remembers the selected paths. No GGG account sign-in is required for this workflow. Do not tell users that the build is live-synced from the game; it is a local PoB2 baseline.

## In-game overlay

Default composition:
- Verdict from the PoB2-backed evaluation pipeline.
- Candidate item name.
- A concise reason.
- Up to five useful measured metric deltas.
- A warning when evidence is partial, the item is unsupported or the engine could not verify a clean restore.

The overlay must not steal focus or block essential game controls. It should be dismissible and positioned away from the cursor. Future improvements can add user-controlled position, scale, opacity and expanded details.

## Desktop dashboard

The home screen answers:
1. Is the PoB2 calculation engine ready?
2. Which saved build is the baseline?
3. Is the in-game hotkey active?

Use clear loading, success, stale, offline and error states. Provide actionable recovery rather than raw stack traces.

## Settings

- Global item-check hotkey: OFF by default until user opts in.
- Compact overlay: ON.
- Local item history: not implemented; do not show an active toggle.
- Build health, background sync, sound and Windows startup: future features; do not imply they work.

## Accuracy and trust

- PoB2 performs item parsing, compatible-slot resolution and actual calculations.
- No generic static stat weights.
- Do not show an upgrade verdict when the evidence is partial or the original build state was not restored.
- Never let demo data appear to be a real character.
- Show that the selected XML is the baseline and remind users to save changes in PoB2.
- Do not claim the baseline is the live in-game character.

## Interaction and performance

- Hotkey immediately shows a lightweight Checking state.
- Keep the calculation worker warm.
- The PoB2 worker is serialized; do not overlap state-changing evaluations.
- Never show a guessed verdict to meet a UI timing target.
- If an evaluation fails, show the reason and retain the ability to retry.
- The overlay must not interrupt gameplay or steal focus.

## Release acceptance criteria

- A first-time user can set up the PoB2 baseline without reading developer docs.
- Once configured, a player can check an item without leaving the game.
- The hotkey performs one user-triggered game copy action and one clipboard read.
- PoB2 is the source of actual item evaluation, not a hand-built stat-weight guess.
- Restore integrity and uncertainty are surfaced honestly.
- A packaged Windows build starts its PoB worker correctly and includes the pinned engine runtime and third-party notices.
