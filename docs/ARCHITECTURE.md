# ExileIQ architecture

## Product promise

A player selects a local Path of Building Community (PoE2) build once. ExileIQ keeps the real PoB2 calculation engine warm. While playing, the player hovers an item and presses a hotkey; ExileIQ captures the item once, asks PoB2 to evaluate it against the selected build, and displays the measured result in a compact overlay. There is no per-item export/import or game alt-tab.

The selected PoB2 XML is the build baseline. It is not a live feed from the character in the game. The player saves their updated build in PoB2 after meaningful character changes; ExileIQ detects the XML revision and reloads it.

## Engine integration

- ExileIQ pins the MIT-licensed ExileLens repository as a Git submodule under vendor/exilelens.
- The submodule provides a persistent JSON-lines worker around the real Path of Building Community PoE2 headless Lua engine.
- ExileIQ's adapter imports the upstream Engine API, configures the local PoB2 installation, loads one selected XML baseline, and reuses the same worker for item checks.
- The upstream evaluation pipeline performs item recognition, PoB parsing, compatible-slot resolution, temporary candidate evaluation, metric calculation, evidence/quality assessment, verdict ranking, and restore verification.
- ExileIQ displays the upstream public verdict and measured metric profile. It does not substitute its own generic stat weights.
- The submodule revision is pinned. Updating it is a deliberate dependency update with license and regression review; it is not automatically advanced.

See THIRD_PARTY_NOTICES.md for the upstream license and pinned commit.

## Application layers

- **Presentation:** PySide6 dashboard, setup workflow, settings, and compact always-on-top overlay.
- **Engine adapter:** PoB2 installation selection, selected XML baseline, engine lifecycle and result shaping.
- **Calculation worker:** dedicated Qt thread managing the persistent PoB2 subprocess; the UI never performs long PoB calculations on its own thread.
- **Item capture:** opt-in Windows global hotkey, foreground-window check, one Ctrl+C request, clipboard sequence check, and at most one clipboard content read per manual key press.
- **Local state:** QSettings stores only the selected PoB2 folder, selected build path and user preferences. PoB2 build data remains in the user's local PoB2 installation.

## Core workflow

### First run

1. Detect a common PoB2 installation or let the user choose its folder.
2. Let the user select one saved PoB2 XML build.
3. Start a persistent worker process and load the build.
4. Display character/build identity and READY state.
5. Let the user enable Ctrl+Shift+I.

### Item check

1. User presses Ctrl+Shift+I while PoE2 is the foreground window.
2. ExileIQ sends one Ctrl+C request to the game.
3. After a short delay, ExileIQ confirms PoE2 is still foreground and that the Windows clipboard sequence number changed.
4. Only then does ExileIQ read clipboard text once.
5. The PoB2 engine parses the item and resolves compatible slots.
6. The engine evaluates each legal slot using its actual calculations.
7. The engine restores the original build state and verifies its fingerprint.
8. The overlay displays the authoritative verdict, concise explanation and measured metric deltas. Unsupported or partial evaluations remain UNCERTAIN/UNSUPPORTED.

### Build freshness

The engine's ensure-build-ready operation checks the selected XML revision on evaluation. If the file changed, the engine reloads the new revision. ExileIQ does not edit the XML. Players should save their PoB2 build after changing gear, gems, passives, weapon sets or relevant configuration.

## Core services

- **Pob2Runtime:** validates the local PoB2 installation, starts the persistent engine and evaluates candidate item text.
- **PobWorker:** owns the runtime on a dedicated Qt thread and returns typed success/failure signals to the UI.
- **HotkeyService:** manually registers Ctrl+Shift+I and checks the foreground window.
- **ItemCaptureService:** one user-triggered copy action and a single clipboard read guarded by a clipboard sequence change.
- **OverlayService:** non-focus-stealing checking, result and error presentation.
- **SettingsStore:** persists local path selections and opt-in preferences.

## Error and accuracy handling

- If the PoB2 folder or XML is invalid, do not mark the app READY.
- If the worker fails to boot, surface a useful error and allow retry.
- If the clipboard did not change, do not read stale clipboard contents.
- If PoB cannot parse the item or resolve a legal slot, show an unsupported/error state.
- If calculation evidence is partial, show UNCERTAIN.
- If the engine cannot verify restoration, do not show a confident verdict.
- Do not log raw item text, clipboard contents or tokens.
- Keep the game in the foreground; the overlay must not steal focus.

## Optional future data sources

GGG OAuth character sync may be evaluated later as an optional way to create/update the baseline. It is not required for the local PoB2 workflow. GGG currently states it cannot process new application registrations. ExileIQ must never borrow another application's credentials, request passwords/session cookies, or reverse-engineer undocumented endpoints.

## Safety and policy

GGG's desktop application policy requires manual macro invocation, one game-interacting action per invocation, and at most one clipboard/screen/log read per manual key press. ExileIQ's hotkey performs one copy action and reads clipboard content once only when the clipboard changes. It does not read game memory, inject into the game, modify game files or automate gameplay.

GGG non-affiliation notice: “This product isn't affiliated with or endorsed by Grinding Gear Games in any way.”
