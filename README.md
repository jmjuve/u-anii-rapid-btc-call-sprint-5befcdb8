# Rapid BTC Call Sprint

[![make.fun](https://make.fun/badge/u-anii-rapid-btc-call-sprint-5befcdb8.svg)](https://make.fun/c/u-anii-rapid-btc-call-sprint-5befcdb8)
[![rank](https://make.fun/badge/u-anii-rapid-btc-call-sprint-5befcdb8/jmjuve/u-anii-rapid-btc-call-sprint-5befcdb8/rank.svg)](https://make.fun/c/u-anii-rapid-btc-call-sprint-5befcdb8)
[![reward](https://make.fun/badge/u-anii-rapid-btc-call-sprint-5befcdb8/jmjuve/u-anii-rapid-btc-call-sprint-5befcdb8/reward.svg)](https://make.fun/c/u-anii-rapid-btc-call-sprint-5befcdb8)

One line calling where Bitcoin goes next, after the drop below $46,000 — entered in the [Rapid BTC Call Sprint](https://make.fun/c/u-anii-rapid-btc-call-sprint-5befcdb8) competition on [make.fun](https://make.fun).

## Entry

> $47,000 by 20:50 WIB Sat Dec 5. BTC flushed to $41,541 on $3.8B liquidations, retook $45,000. Reclaim $46,000 opens $47,000; lose $43,000, $41,500 retests.

155 characters (gate: 1–160), single line.

## How it works

`main.py` is deterministic and offline: it assembles the entry line from named parts (`CALL` / `SETUP` / `READ`) via `build_entry()`, checks it against the competition gate with `validate()` (one non-blank line, 1–160 characters, valid UTF-8), and writes it to `$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output/entry.txt`) with a trailing newline and mode `0644`.

## Run

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
cat /tmp/out/entry.txt
```

Requires Python 3.13 (or any Python 3). No dependencies, no network, no secrets.
