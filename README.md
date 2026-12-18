# ExileIQ

A Windows-first Path of Exile 2 item optimizer built around one promise: **check an item in-game without exporting or importing a build every time.**

## How it works

1. Install Path of Building Community (PoE2).
2. In ExileIQ, select the PoB2 installation and one saved PoB2 build. This is a one-time baseline selection.
3. ExileIQ starts a persistent, local PoB2 calculation worker.
4. In Path of Exile 2, hover an item and press **Ctrl+Shift+I**.
5. ExileIQ asks the game to copy that item once, passes the text to PoB2, evaluates the candidate against the correct equipped slot, and shows the result in a compact overlay.
6. Click **Update Full Build** whenever you start a session or want a fresh calculation baseline. Save any character changes in PoB2 first; the button then restarts the local calculation worker and reloads the selected build.

No GGG account sign-in is required for this workflow. ExileIQ uses your local PoB2 build file as the character baseline. It does not read game memory, inject into the game, or automate gameplay.

## Current implementation

- PySide6 desktop shell with charcoal / electric-blue styling.
- One-time PoB2 installation and build selection, saved locally.
- Pinned MIT-licensed ExileLens PoB2 worker as a Git submodule.
- Persistent PoB2 subprocess, loaded once and reused for item checks.
- PoB2's real item parser, slot compatibility logic, calculation engine, metric profile and evidence-aware verdict pipeline.
- In-game-first Ctrl+Shift+I capture: foreground-game check, one Ctrl+C request, clipboard change check, one clipboard content read.
- Compact, non-focus-stealing overlay with measured metric deltas.
- One-click **Update Full Build** action: restarts the PoB2 worker, re-parses the selected saved build, and rebuilds calculation state on demand.
- Build-file revision detection; updated PoB2 XML is also reloaded automatically when changed.
- CI tests and a portable Windows build artifact.

This is an early integration build. It still needs real Windows/PoE2 end-to-end testing across item classes, weapon layouts, build variants, display modes and PoB2 updates. Treat any unsupported or incomplete calculation as UNCERTAIN/UNSUPPORTED; do not use an unvalidated result as a gear decision.

## Setup

**Important:** clone with submodules. A normal GitHub ZIP download does not include the pinned calculation engine.

    git clone --recurse-submodules https://github.com/zacbased/ExileIQ.git
    cd ExileIQ
    py -3.11 -m venv .venv
    .\.venv\Scripts\Activate.ps1
    python -m pip install --upgrade pip
    python -m pip install -e ".[dev]"
    exileiq

See [Quick Setup](docs/USER_SETUP.md) for selecting the PoB2 folder/build and enabling the hotkey.

## Engine and attribution

ExileIQ uses the real Path of Building Community PoE2 calculation engine through the [ExileLens](https://github.com/arewoz/ExileLens) project, pinned as a Git submodule at a reviewed commit. ExileLens is MIT-licensed; see [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md) and the submodule's LICENSE file.

ExileIQ does not copy or redistribute Grinding Gear Games' proprietary game assets. Users install PoB2 separately from its official project.

## Accuracy and limitations

- The selected local PoB2 XML is the build baseline; it is not a live read of the character currently running in the game.
- Save changes in PoB2 when gear, skills, passives, weapon sets or configuration change, then click **Update Full Build** to force a full worker restart and recalculation. ExileIQ also notices a changed file and refreshes the worker state automatically.
- ExileIQ does not currently fetch live character data or market listings/prices. The refresh updates your build baseline; it does not synchronize the trade market.
- A PoB2 build must accurately reflect the character. If it is stale, the comparison is stale.
- PoB2 determines which item slots are compatible and measures actual build outputs. ExileIQ does not use generic stat weights.
- Unmodeled mechanics, ambiguous slots, unsupported item classes, incomplete metrics or restore failures must not produce a confident directional verdict.
- GGG OAuth character sync may be explored separately if ExileIQ obtains its own approved client. It is not a dependency for the local PoB2 workflow.

## Safety and privacy

- No game-memory reads, process injection, game-file modifications or automated gameplay.
- No continuous clipboard monitoring.
- One user-initiated item copy per hotkey press; clipboard content is read once only when Windows reports that the clipboard changed.
- Raw item text and clipboard content are not written to application logs.
- Character builds and calculations remain local.
- ExileIQ is an independent fan project. “This product isn't affiliated with or endorsed by Grinding Gear Games in any way.”

## Development

    pytest

See [architecture](docs/ARCHITECTURE.md), [in-game workflow](docs/IN_GAME_WORKFLOW.md), [roadmap](docs/ROADMAP.md), and [third-party notices](THIRD_PARTY_NOTICES.md).
