# Tiny Checkers — 32-Square Alpha-Beta Engine in 4 KB of Python
[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?ref=41fw6r6c)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/hajilok/tiny-checkers-01-run-20261201-r2/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?ref=41fw6r6c)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/hajilok/tiny-checkers-01-run-20261201-r2/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?ref=41fw6r6c)

A complete English-draughts engine in a single 4 KB Python file. Negamax alpha-beta search with iterative deepening, a transposition table, principal-variation search, late-move reductions, killer-move and history heuristics, and capture-only quiescence. Move generation handles compulsory multi-jumps and crowning exactly per the OpenSpiel dialect. The search runs on a fixed node budget (18,000 + 2,100 per piece on the board), with no wall clock and no randomness, so every move is fully deterministic and replay-safe.
