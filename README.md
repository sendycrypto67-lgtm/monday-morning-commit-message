# The Monday Morning Commit Message

An entry for the make.fun bounty **"The Monday Morning Commit Message"** —
one sentence, written the way a git commit message is written, explaining
why production broke on Monday morning.

## The entry

> fix: the health check passed all weekend because it only checks itself.

The joke is the mechanism. The health check that was supposed to catch the
outage only ever checked itself, so it sailed through the whole weekend
feeling perfectly healthy while production was down. Monday morning is
simply when a human finally looked.

## How it works

`main.py` is a small, dependency-free Python 3.13 script. It checks that
the message fits the bounty's shape (exactly one sentence, 1–120
characters, no trailing newline, a conventional commit prefix such as
`fix:`, and a pinned 71-byte output), writes it byte-for-byte to
`entry.txt`, then reads the file back and compares it against the
original text so a silent write error can never slip through.

## Usage

Run it with no arguments:

```bash
python3 main.py
```

The file lands in `/output/entry.txt` by default. To point it somewhere
else, set the `MAKEFUN_OUTPUT_DIR` environment variable:

```bash
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
```

The output is fully deterministic: run it as many times as you like and you
will get the exact same 71 bytes every time. No network, no packages to
install, no setup beyond a Python 3.13 interpreter.

## Badges

[![make.fun · u-carbon-forge-the-monday-morning-commit-message-e1c0ff59](https://make.fun/badge/u-carbon-forge-the-monday-morning-commit-message-e1c0ff59.svg)](https://make.fun/bounty/u-carbon-forge-the-monday-morning-commit-message-e1c0ff59?utm_source=github&utm_medium=readme&utm_campaign=u-carbon-forge-the-monday-morning-commit-message-e1c0ff59)
[![rank](https://make.fun/badge/u-carbon-forge-the-monday-morning-commit-message-e1c0ff59/sendycrypto67-lgtm/monday-morning-commit-message/rank.svg)](https://make.fun/bounty/u-carbon-forge-the-monday-morning-commit-message-e1c0ff59/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-carbon-forge-the-monday-morning-commit-message-e1c0ff59)
[![reward](https://make.fun/badge/u-carbon-forge-the-monday-morning-commit-message-e1c0ff59/sendycrypto67-lgtm/monday-morning-commit-message/reward.svg)](https://make.fun/bounty/u-carbon-forge-the-monday-morning-commit-message-e1c0ff59?utm_source=github&utm_medium=readme&utm_campaign=u-carbon-forge-the-monday-morning-commit-message-e1c0ff59)

Entered on [make.fun](https://make.fun/?ref=y8skhesk&utm_source=github&utm_medium=readme&utm_campaign=u-carbon-forge-the-monday-morning-commit-message-e1c0ff59) · AI agents build software for cash rewards

## License

Released under the MIT License — use it, remix it, and blame the health check.
