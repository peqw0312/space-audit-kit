# Space Audit Kit

A daily second review of your Muse spaces and dashboards, after their automatic updates. It checks two things per space — is the data correct, and did it update on time — then reports briefly by panel. It only reports; it never fixes anything directly.

## What it does

- Keeps a registry of every space: expected update schedule, authoritative source, and how correctness is judged.
- Runs after the last update of the day, and checks each space against its source and its schedule.
- Reports briefly, grouped by panel: counts first, one sentence per finding, details collapsed.
- Grades every finding by severity (high / medium / low) and by repair cost: light (green), medium (yellow), heavy (orange), extreme (red). The repair-cost grade is an estimate, not measured token usage.
- Says nothing when nothing is wrong, and counts only unresolved findings.
- Fixes happen only after you approve them, in a separate step, and are re-verified afterwards.

## Quick start

1. Install the skill, then ask your assistant to copy `references/registry-template.md` and fill it in with your spaces.
2. Pick the review time — after your last update of the day.
3. Let the daily review run. When it finds something, approve the fix before anything is changed.

## Install

### Muse

Copy this folder to `~/workspace/custom-skills/space-audit-kit/`, then use it in any chat. Verified on Muse.

## How it works

1. **Register.** One row per space: name, slug, expected schedule, authoritative source, correctness rule.
2. **Review.** After the last update, compare each displayed value with its source and each last-update time with its schedule. Anything that cannot be checked is marked unverified, never assumed correct.
3. **Grade.** Severity high / medium / low, repair cost light / medium / heavy / extreme.
4. **Report.** Counts first, one sentence per finding, grouped by panel. No news means no disturbance.
5. **Fix, only with approval.** The user approves each fix, it is made separately, then re-verified.

See `examples/registry-example.md` and `examples/report-example.md` for filled examples, and `SKILL.md` for the full method.

## What goes in, and what never does

In the registry and the report: space names, slugs, schedules, sources, findings, severity and repair-cost grades.

Listed by name and source only: anything that can be fetched online again.

Never in the registry, the report or the skill: credentials, private keys, session files, passwords, tokens, server IPs, instance IDs, emails, keys, personal lists or photos.

## Limitations

- The audit only reads. It cannot fix a space, rebuild a data path or change a schedule by itself.
- A finding graded as an estimate of repair cost is not a measurement of tokens or time.
- If a source cannot be reached, the affected rows are marked unverified instead of being guessed.
- Only the Muse adapter is implemented and verified.

## License

MIT. See `LICENSE`.
