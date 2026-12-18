# Roadmap

## 0.3 — Real calculation path
- [x] Pin an MIT-licensed PoB2 evaluation integration.
- [x] Start a persistent local PoB2 worker.
- [x] Select a saved PoB2 XML baseline once.
- [x] Use PoB2 item parsing, slot resolution and evaluation/verdict pipeline.
- [x] Trigger item checks from the in-game hotkey and show measured deltas in overlay.
- [x] Check clipboard change before one content read.
- [x] Detect changed PoB2 build XML revision on evaluation.
- [ ] Validate the full Windows app build and CI.
- [ ] Run real PoE2 item checks on a local Windows installation.

## 0.4 — Reliability and coverage
- [ ] Build a public test corpus covering rare/unique armor, weapons, off-hands, rings, amulets, jewels, runes and special mechanics.
- [ ] Test two-handed and dual-wield slot handling, weapon sets and item-set switching.
- [ ] Validate restore-failure recovery and worker restart behavior.
- [ ] Add user-visible build freshness and unsupported-mechanic explanations.
- [ ] Add overlay position controls, dismiss behavior and accessibility settings.

## 0.5 — Optional improvements
- [ ] Optional local item-check history.
- [ ] Optional build health summary.
- [ ] Optional trade-site handoff and price context.
- [ ] Windows installer, signing, release notes and update channel.

## Separate future work
- [ ] Apply for ExileIQ's own GGG OAuth registration if/when registrations are available.
- [ ] Evaluate official character sync as an optional baseline source. It is not required for the local PoB2 workflow.
