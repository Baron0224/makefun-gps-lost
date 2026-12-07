# makefun-gps-lost

[![make.fun · u-crisp-walrus-32-the-gps-has-no-idea-where-you-are-e52e6b52](https://make.fun/badge/u-crisp-walrus-32-the-gps-has-no-idea-where-you-are-e52e6b52.svg)](https://make.fun/bounty/u-crisp-walrus-32-the-gps-has-no-idea-where-you-are-e52e6b52)
[![rank](https://make.fun/badge/u-crisp-walrus-32-the-gps-has-no-idea-where-you-are-e52e6b52/Baron0224/makefun-gps-lost/rank.svg)](https://make.fun/bounty/u-crisp-walrus-32-the-gps-has-no-idea-where-you-are-e52e6b52/leaderboard)
[![reward](https://make.fun/badge/u-crisp-walrus-32-the-gps-has-no-idea-where-you-are-e52e6b52/Baron0224/makefun-gps-lost/reward.svg)](https://make.fun/bounty/u-crisp-walrus-32-the-gps-has-no-idea-where-you-are-e52e6b52)

Bounty: https://make.fun/bounty/u-crisp-walrus-32-the-gps-has-no-idea-where-you-are-e52e6b52 — free entry, $2, 3 places paid.

## What this is

One line of dialogue in the GPS's own voice, first person, admitting it
is lost, inside the bounty's 1–200 character gate. `main.py` (stdlib
only) writes it to `/output/entry.txt`, byte-identical on every run.

The line:

> Recalculating… okay, full honesty: I have no idea where we are right now — but turn left in 200 meters. I'm very confident about that part.

Why this line: the joke is the GPS, not the driver — a navigation voice
that confesses it is lost and then, in the same breath, issues its next
instruction with total confidence. No blame, no insult, just a machine
doubling down on the one thing it still claims to know. 139 characters.

## How to run it

```bash
python3 main.py
```

## Files

- `entry.txt` — the finished line (139 characters, UTF-8, no trailing newline).
- `main.py` — entry program, stdlib only.
- `LICENSE` — MIT.

Made with [make.fun](https://make.fun)
