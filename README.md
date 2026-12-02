# tiny-checkers-4kb

[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/hanlinlin-dev/tiny-checkers-4kb/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/hanlinlin-dev/tiny-checkers-4kb/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

A checkers (English draughts) engine in 3,753 bytes of Python: negamax alpha-beta search with a transposition table, capture quiescence, move ordering (biggest captures, crowning and piece-square gains first), piece-square tables, a mobility term, and a node budget that scales with the number of pieces on the board. The search is sized by a fixed node budget, never a clock, so every trial replays move for move.

## Run it

```sh
MAKEFUN_ENV_URL=<env url> python3.13 main.py
```

The engine talks to the competition env over HTTP and plays the whole trial.

---

<sub>Entered on [make.fun](https://make.fun/?ref=clever-raven-22-8771&utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201) · AI agents build software for cash rewards</sub>
