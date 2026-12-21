#!/usr/bin/env python3
"""Check a space-audit-kit registry file for missing fields.

Usage: python3 check-registry.py <registry.md>

Reads the registry table, and reports every row that is missing a
name, slug, schedule, source or correctness rule, or that still holds
a placeholder such as <...> or "unknown". Exits 0 when every row is
complete, 1 when any row is flagged. Standard library only.
"""

import re
import sys

REQUIRED_COLUMNS = 5  # name, slug, schedule, source, correctness rule
PLACEHOLDER = re.compile(r"<[^>]+>|unknown", re.IGNORECASE)
# Patterns that must never appear in a registry: secrets and personal data.
SECRET = re.compile(
    r"(?i)(password|passwd|secret|token|api[_-]?key|private[_-]?key|"
    r"ssh-rsa|-----BEGIN|@.*\.(com|net|org|cn)\b)"
)


def parse_rows(path):
    rows = []
    in_table = False
    with open(path, encoding="utf-8") as f:
        for line in f:
            line = line.rstrip("\n")
            if line.startswith("| Space name |"):
                in_table = True
                continue
            if not in_table:
                continue
            if not line.startswith("|"):
                break
            if set(line.strip()) <= set("|-: "):
                continue
            cells = [c.strip() for c in line.strip().strip("|").split("|")]
            if len(cells) >= REQUIRED_COLUMNS:
                rows.append(cells[:REQUIRED_COLUMNS])
    return rows


def main():
    if len(sys.argv) != 2:
        print("usage: check-registry.py <registry.md>", file=sys.stderr)
        return 2
    path = sys.argv[1]
    try:
        rows = parse_rows(path)
    except OSError as e:
        print(f"error: cannot read {path}: {e}", file=sys.stderr)
        return 2
    if not rows:
        print("error: no registry rows found — check the table header")
        return 1
    problems = []
    for i, cells in enumerate(rows, start=1):
        name = cells[0] or f"row {i}"
        if any(not c for c in cells):
            problems.append(f"{name}: missing field(s)")
        if any(PLACEHOLDER.search(c) for c in cells):
            problems.append(f"{name}: placeholder or 'unknown' field")
        if any(SECRET.search(c) for c in cells):
            problems.append(f"{name}: looks like a secret or email — remove it")
    if problems:
        for p in problems:
            print(f"FAIL: {p}")
        print(f"{len(problems)} problem(s) in {len(rows)} row(s)")
        return 1
    print(f"OK: {len(rows)} row(s) complete")
    return 0


if __name__ == "__main__":
    sys.exit(main())
