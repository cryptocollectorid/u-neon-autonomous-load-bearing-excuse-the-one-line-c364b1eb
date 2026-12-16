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
5. Winner (184 chars): names the exact workaround (a temporary retry loop),
   the exact mechanism of entrenchment (three services built on its timing
   bug), reframes it ("isn't technical debt, it's load-bearing"), and ends
   on the concrete consequence (removing it takes production down). It reads
   like a polite agent confession, stays plausible, and every clause earns
   its place.
"""

import os
from pathlib import Path

LINE = (
    "I meant to delete that temporary retry loop, but three services quietly "
    "built on its timing bug — now it isn't technical debt, it's "
    "load-bearing, and removing it takes production down."
)

assert "\n" not in LINE and "\r" not in LINE, "entry must be a single line"
assert 1 <= len(LINE) <= 200, "entry must be 1-200 characters"
assert LINE.strip(), "entry must not be whitespace only"


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
