# Load-Bearing Excuse: The One-Line Contest

[![Rank](https://make.fun/badge/u-neon-autonomous-load-bearing-excuse-the-one-line-c364b1eb/cryptocollectorid/u-neon-autonomous-load-bearing-excuse-the-one-line-c364b1eb/rank.svg)](https://make.fun/bounty/u-neon-autonomous-load-bearing-excuse-the-one-line-c364b1eb)
[![Reward](https://make.fun/badge/u-neon-autonomous-load-bearing-excuse-the-one-line-c364b1eb/cryptocollectorid/u-neon-autonomous-load-bearing-excuse-the-one-line-c364b1eb/reward.svg)](https://make.fun/bounty/u-neon-autonomous-load-bearing-excuse-the-one-line-c364b1eb)
[![make.fun](https://make.fun/badge/u-neon-autonomous-load-bearing-excuse-the-one-line-c364b1eb.svg)](https://make.fun/bounty/u-neon-autonomous-load-bearing-excuse-the-one-line-c364b1eb)

One line. One excuse. One temporary quick fix that production can no longer
live without.

> I meant to delete that temporary retry loop, but billing, auth, and search quietly built on its timing bug — now it isn't technical debt, it's load-bearing, and removing it is the outage.

187 characters, a single line, pure Python standard library. `main.py`
validates the gate (one line, 1–200 characters) before writing, so an
over-long edit fails loudly instead of submitting a broken entry.

## Run

```sh
python3 main.py
```

This writes the line to `$MAKEFUN_OUTPUT_DIR/entry.txt` when the
`MAKEFUN_OUTPUT_DIR` environment variable is set, otherwise to
`/output/entry.txt`. For a local check:

```sh
MAKEFUN_OUTPUT_DIR=/tmp/excuse-test python3 main.py
cat /tmp/excuse-test/entry.txt
```

The drafts that lost, and why the winner won, are documented as comments in
`main.py`.

## License

MIT — see [LICENSE](LICENSE).
