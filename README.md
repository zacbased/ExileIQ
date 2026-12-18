# ExileIQ

A Windows-first Path of Exile 2 companion designed around compact, trustworthy in-game item checks.

**Core experience:** choose a character, sync its latest available data, hover an item in PoE2, press a hotkey, and read a compact result overlay. The desktop dashboard is secondary and keeps setup simple.

## Current development status

The repository now contains:
- A PySide6 desktop shell with dark charcoal / electric-blue styling.
- A clearly labeled local demo character provider and one-click demo sync.
- Timestamped local character snapshot storage.
- Conservative parsing of a manually copied PoE item.
- An opt-in Windows global hotkey that checks the foreground window, sends one Ctrl+C request, and reads the clipboard once.
- A compact, non-focus-stealing overlay.
- A comparison boundary that deliberately returns **UNCERTAIN** until a validated calculation engine is integrated.
- Initial automated tests, Windows setup instructions, and a CI workflow.

**This is an early developer build, not a finished optimizer.** It does not yet connect to GGG accounts, synchronize real characters, calculate actual item upgrades, or support a release installer. Do not use its current output to make gear decisions. Demo characters are fake sample profiles.

## Try it on Windows

See [Quick setup guide](docs/USER_SETUP.md). In short:

```powershell
py -3.11 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
python -m pip install -e ".[dev]"
exileiq
```

Then select **Load demo characters**. The optional Ctrl+Shift+I item-capture prototype can be enabled in Settings. It only works when the PoE game is the foreground window.

## Important GGG API and policy constraints

GGG's official developer documentation currently says it is unable to process new OAuth application registrations. Production account sign-in therefore cannot be enabled until ExileIQ receives its own legitimate public OAuth client. The API mostly provides read-only server-side snapshots, not a continuous live stream. Exact PoE2 character field coverage must be validated before building the calculation pipeline.

GGG also requires independent desktop tools to use public OAuth clients, follow strict one-action manual macro rules, and read clipboard/screen/log data no more than once per manual key press with clear user awareness. Interacting with game memory or modifying game files is prohibited. ExileIQ must follow those rules, honor rate-limit headers, and never borrow another app's credentials or request passwords/session cookies.

Official documentation: https://www.pathofexile.com/developer/docs

## Product principles

- Compact in-game comparison first; friendly desktop dashboard second.
- Optional features stay behind individual settings.
- No saved PoB2 build requirement for the player.
- No game-memory reading, process injection, game-file modification or automated gameplay.
- No continuous clipboard monitoring.
- No raw item text, tokens or unrelated clipboard contents in logs.
- Missing data or unsupported mechanics produce PARTIAL/UNCERTAIN, never a fabricated score.
- Account data and calculations remain local wherever practical.
- Include GGG's required notice: “This product isn't affiliated with or endorsed by Grinding Gear Games in any way.”

## Next engineering milestones

1. Validate and document the actual PoE2 fields exposed by GGG's supported API.
2. Obtain ExileIQ's own public OAuth client registration before enabling real sign-in.
3. Implement secure OAuth, character discovery, rate-limit-aware sync and snapshot freshness.
4. Integrate and test the local PoB2-compatible calculation worker against golden fixtures.
5. Improve item parsing, slot substitution, defense/offense deltas and uncertainty reporting.
6. Harden the global hotkey/overlay against supported Windows display modes and accessibility needs.
7. Add local history, optional build health, installer, update process and security review.

See [architecture](docs/ARCHITECTURE.md), [in-game workflow](docs/IN_GAME_WORKFLOW.md), [product UX specification](docs/PRODUCT_UX_SPEC.md), and [quick setup](docs/USER_SETUP.md).

ExileIQ is an independent fan project and is not affiliated with or endorsed by Grinding Gear Games or Path of Building.
