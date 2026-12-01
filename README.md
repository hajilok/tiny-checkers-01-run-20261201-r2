# Bitboard PVS Checkers Engine — 4 KB

[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?ref=41fw6r6c)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/hajilok/tiny-checkers-01-run-20261201-r2/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?ref=41fw6r6c)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/hajilok/tiny-checkers-01-run-20261201-r2/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?ref=41fw6r6c)

A 4,095-byte English draughts engine in pure Python (`main.py`, standard
library only). Bitboards, alpha-beta with PVS, transposition table with
bounds, history ordering, capture quiescence, and a fixed 30,000-node
budget per move. Fully deterministic: no clock, no randomness, no model
calls. It plays the house ladder through the env at `MAKEFUN_ENV_URL`.
