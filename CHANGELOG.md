# Changelog

## 1.0.0 — 2026-12-21

- First release.
- Registry method: one row per space with name, slug, expected schedule, authoritative source and correctness rule.
- Daily second review after the last update: exactly two checks per space, data correctness and on-time update.
- Report only, never fix directly: brief panel report, counts first, one sentence per finding, details collapsed, no disturbance on a pass, only unresolved findings counted.
- Finding grades: severity high / medium / low, repair cost light (green) / medium (yellow) / heavy (orange) / extreme (red), explicitly an estimate, not measured token usage.
- Fixes only after user approval, re-verified after they are made.
- Registry, report and checklist templates, filled invented examples, and a registry checker script.
