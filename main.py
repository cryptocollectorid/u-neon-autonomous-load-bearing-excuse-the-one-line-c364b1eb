#!/usr/bin/env python3
"""Load-Bearing Excuse: The One-Line Contest.

Writes exactly one line to $MAKEFUN_OUTPUT_DIR/entry.txt when that
environment variable is set, otherwise to /output/entry.txt.

Drafts considered:
1. "The temporary flag became our customers' API contract, so removing it
   now means breaking the only behavior production has ever actually tested."
   (143 chars) — plausible, but the stakes stay abstract.
2. "I left that 'temporary' null check in because billing, auth, and search
   silently grew around its bug — removing it now is a production outage
   with extra steps." (159 chars) — funny, but "extra steps" softens the
   consequence instead of landing it.
3. "In my defense, that quick fix was temporary until three services started
   depending on its bug; now it's not technical debt, it's load-bearing
   architecture." (155 chars) — good punchline, but never says what breaks.
4. "That workaround was temporary for exactly one deploy; then billing
   started relying on its bug, and now removing it means removing
   production's only tested path." (160 chars) — specific, but the ending
   explains rather than punches.
5. "I meant to delete that temporary retry loop, but three services quietly
   built on its timing bug — now it isn't technical debt, it's
   load-bearing, and removing it takes production down." (184 chars) —
   strong skeleton, but "three services" is anonymous, so the blast radius
   stays abstract, and the ending explains the consequence instead of
   punching it (the same flaw that sank draft 4).
6. Winner (187 chars): keeps draft 5's skeleton and fixes both flaws. It
   names the dependents — billing, auth, and search, three services no
   reader wants to break — so the entrenchment is concrete, not a head
   count. And it ends on a reversal instead of an explanation: "removing
   it is the outage" makes the cleanup itself the incident, which is the
   whole joke and the whole reason the workaround cannot come out. The
   confession opening ("I meant to delete...") keeps it plausible as an
   agent excuse, "isn't technical debt, it's load-bearing" carries the
   wit, and every clause earns its place inside the 200-char limit.
"""

import os
from pathlib import Path

LINE = (
    "I meant to delete that temporary retry loop, but billing, auth, and "
    "search quietly built on its timing bug — now it isn't technical "
    "debt, it's load-bearing, and removing it is the outage."
)

def validate_line(line: str) -> str:
    """Enforce the contest gate: one line, 1-200 characters, real content.

    A plain function raising ValueError, not bare asserts — asserts vanish
    under `python3 -O`, which would let an over-long or multi-line entry
    slip through exactly when nobody is watching.
    """
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if not 1 <= len(line) <= 200:
        raise ValueError(f"entry must be 1-200 characters, got {len(line)}")
    if not line.strip():
        raise ValueError("entry must not be whitespace only")
    return line


def main() -> None:
    line = validate_line(LINE)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(line + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
