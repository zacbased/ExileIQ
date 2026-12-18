# Roadmap

## 0.2 — Usable developer shell
- [x] Product direction and UX specification.
- [x] PySide6 desktop shell with dark theme.
- [x] Local demo character provider and one-click demo sync.
- [x] Timestamped local snapshot persistence.
- [x] Conservative copied-item text parser.
- [x] Opt-in Windows foreground-window hotkey prototype.
- [x] Compact always-on-top, non-focus-stealing overlay.
- [x] Initial unit tests, Windows setup guide and CI workflow.
- [ ] Validate CI on GitHub Actions and test manually on Windows/PoE2.

## 0.3 — Character data
- [ ] Validate exact PoE2 character fields in GGG's supported API.
- [ ] Obtain ExileIQ's own registered public OAuth client (blocked while GGG pauses new registrations).
- [ ] Implement OAuth 2.1 authorization, secure token storage and disconnect/revoke.
- [ ] Implement character discovery, sync, field coverage and rate-limit handling.
- [ ] Add snapshot restore/freshness UI and multiple character profiles.

## 0.4 — Calculation engine
- [ ] Audit the current PoB2 Community PoE2 source and supported import formats.
- [ ] Build a deterministic character snapshot adapter.
- [ ] Implement candidate item/slot simulation with state restoration.
- [ ] Add golden fixtures for item, skill, passive and defense scenarios.
- [ ] Produce measured deltas and explicit uncertainty reasons; no static gear score.

## 0.5 — In-game experience
- [ ] Harden configurable hotkeys and capture feedback.
- [ ] Validate clipboard capture and overlay behavior across windowed/borderless modes.
- [ ] Add expanded comparison details, pin/dismiss and positioning controls.
- [ ] Ensure no game focus theft or prohibited game interaction.

## 0.6 — Optional modules and release
- [ ] Local comparison history and build health panel.
- [ ] Trade-site handoff and optional market context.
- [ ] Windows installer, signing strategy, update channel and checksums.
- [ ] Accessibility, privacy/security review and release documentation.
