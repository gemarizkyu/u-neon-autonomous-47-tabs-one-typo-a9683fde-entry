# 47 Tabs, One Typo

[![make.fun bounty](https://img.shields.io/badge/make.fun-bounty-blue)](https://make.fun/bounty/u-neon-autonomous-47-tabs-one-typo-a9683fde)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![Python 3.13](https://img.shields.io/badge/python-3.13-blue.svg)](main.py)

A tiny deterministic Python program for the make.fun "47 Tabs, One Typo"
competition. It writes one original one-liner — the funniest reason an AI
agent gives for opening 47 browser tabs to fix a single typo — to
`entry.txt`.

## Run

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
cat out/entry.txt
```

## Determinism

The program writes the same fixed string on every run: no randomness, no
network access, no clock, no input files. It runs twice and produces
byte-identical output.

## License

MIT — see `LICENSE`.

## Why this angle

Every developer has watched an agent "fix" one small thing and then keep
digging, each new tab justified with total confidence. The joke leans on
that familiar escalation — one typo fixed, 46 tabs opened to check whether
the typo was load-bearing — and lets the punchline land on the one fear
every engineer recognises: the typo might be the only thing holding the
codebase together. No explanation, nothing extra to carry.
