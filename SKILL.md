---
name: space-audit-kit
description: "Run a daily second review of your Muse spaces and dashboards after their automatic updates: check each one for correct data against its authoritative source and for updating on time against its schedule, then report briefly by panel. Report only, never fix anything directly."
---

# Space Audit Kit

## Set up the registry first

- Copy `references/registry-template.md` to the user's workspace and fill it in together with the user. One row per space, page or dashboard. Never start a review without a filled registry.

- Every row needs the same four fields: the space name and slug, its expected update schedule, its authoritative source, and how correctness is judged for it. If any field is missing, mark that row unverified and say so in the report — do not guess the schedule or the source.

- Record every space the same way, by name, slug, schedule, source and correctness rule. Never write one of the user's real project names into the method as the example; the worked example in `examples/` is invented.

- Keep the registry small: names, slugs, schedules and sources only. Anything that can be fetched online again is listed by name and source only. Never put credentials, passwords, tokens, server IPs, instance IDs, emails, keys, personal paths, personal lists, photos or avatar images into the registry, the report or the skill.

## Run the review after the last update

- Run the review after the last scheduled update of the day, never before it. If an update time is unknown, say the review may be early and mark the affected rows unverified.

- Check exactly two things per space, and nothing else:
  1. **Is the data correct?** Compare each displayed value against the authoritative source named in the registry. Recompute a derived value independently when the registry says how. A value that cannot be checked against its source is unverified, never assumed correct.
  2. **Did it update on time?** Compare the last-update time shown on the space against its expected schedule in the registry. A space with no visible last-update time is unverified on this check.

- Verify before disputing: if the user reports a value has changed, re-check the live source before arguing. Never use yesterday's check or an old record to dispute a fresh report.

- Never present an unverified claim as fact. Write "unverified" or "could not check" and say why. Leave a value blank when it cannot be measured.

- Read the space as the user sees it. Do not trust the code that produced it; check the rendered page, not the build log.

## Report only, never fix

- The audit reports findings. It never edits, rebuilds or fixes another space directly. Fixes happen only after the user approves them, in a separate step, and are re-verified after they are made.

- If nothing is wrong, do not disturb the user. Record a pass and say nothing, unless the user asked for a pass report.

- Report briefly, grouped by panel or space, in this order:
  1. Counts first: how many spaces passed, how many have findings, how many findings are unresolved.
  2. One sentence per finding, with its space, its severity and its repair-cost grade.
  3. Details collapsed or in a second section, never in the headline.

- Count only unresolved findings. Resolved findings stay in the record as resolved and are not counted again.

- Keep the report template in `references/report-template.md` and the review checklist in `references/review-checklist.md`. Fill the template in order and do not add sections the user did not ask for.

## Grade every finding twice

- **Severity** — high, medium or low. High means a user-facing number is wrong or a space missed its update entirely. Medium means a value is unverified or a detail is inconsistent. Low means a cosmetic or wording issue with no wrong number.

- **Repair cost** — four grades, shown with a colour word: light (green), medium (yellow), heavy (orange), extreme (red). Grade by how much work the fix is likely to take: a wording fix is light, a data-source or cross-page sync fix is medium, a rebuild of a data path is heavy, a fix that touches several spaces or a broken source is extreme.

- The repair-cost grade is an estimate, not a measurement. Say so wherever it appears. Never present it as measured token usage or measured time.

## Schedule the review

- Set one daily job that runs after the last update of the day, at the time the user chose. If the user's spaces update at different times, run after the latest one.

- The review job only reads and reports. It never writes to another space and never changes a schedule.

- If a review run fails or a source cannot be reached, report the failure with the error instead of silently skipping it, and mark the affected rows unverified.

## Add a space to the registry

- When the user adds a space, add one registry row with all four fields, and ask the user for any field they did not supply.

- When the user deletes a space, mark its row deleted with the date and reason, and stop checking it.

- Re-run the registry check in `scripts/check-registry.py` after any registry change, and fix any row it flags before the next review.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.
