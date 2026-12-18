# Upstream review: ExileLens

Repository: https://github.com/arewoz/ExileLens
Reviewed: 2026-12-18
Default branch: main
Latest release observed: v1.2.0 (published 2026-12-17)
License: MIT License, Copyright (c) 2026 ExileLens contributors.

## Useful behavior
- PoB2 saved-build item comparison.
- Upgrade, downgrade, sidegrade and UNCERTAIN verdicts.
- Separate offensive, defensive and utility impact.
- Detailed comparison breakdown.
- User-configurable hotkeys.
- Trade-site handoff without the app directly contacting trade.
- Local-first processing and explicit clipboard behavior.
- Build freshness/sync awareness and partial-mechanic warnings.

## Constraints
- Reads saved PoB2 build, not live character state.
- Requires Path of Building Community for PoE2.
- Some mechanics and special jewels can produce partial/uncertain results.
- Connected GitHub account has read-only permission on upstream.

## Integration policy
Do not copy source before revision/dependency audit. If incorporated, preserve MIT notices and record source commit, files copied, modifications and dependency notices. No upstream source is copied in this initial scaffold.
