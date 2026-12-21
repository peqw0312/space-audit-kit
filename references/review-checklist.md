# Review Checklist

Run through this list every review, in order. Tick each item off, or mark it unverified with a reason.

## Before the review

- [ ] The review starts after the last scheduled update of the day.
- [ ] The registry is filled in and `scripts/check-registry.py` passes on it.
- [ ] Every row has a name, slug, schedule, source and correctness rule, or is marked unknown.

## Per space

- [ ] Data correctness: every displayed value compared with its authoritative source.
- [ ] Derived values recomputed independently where the registry says how.
- [ ] On-time update: the last-update time shown compared with the expected schedule.
- [ ] A value that cannot be checked is marked unverified, never assumed correct.
- [ ] A space with no visible last-update time is marked unverified on the on-time check.

## Grading

- [ ] Every finding has a severity: high, medium or low.
- [ ] Every finding has a repair-cost grade: light (green), medium (yellow), heavy (orange) or extreme (red).
- [ ] The report states the repair-cost grade is an estimate, not measured token usage.

## Reporting

- [ ] Counts come first: passed, with findings, unresolved, unverified.
- [ ] One sentence per finding, grouped by panel or space.
- [ ] Details are collapsed or in a second section, never in the headline.
- [ ] Only unresolved findings are counted; resolved findings are listed as resolved.
- [ ] Nothing was edited, rebuilt or fixed in another space during the review.
- [ ] If nothing is wrong, the user is not disturbed.

## After the review

- [ ] Fixes are listed as needing a decision, and only happen after the user approves them.
- [ ] Every fix is re-verified after it is made.
- [ ] A failed run or unreachable source is reported with the error, not silently skipped.
