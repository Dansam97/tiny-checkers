# Tiny Checkers — DanimsFang

[![Tiny Checkers](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/competitions/tiny-checkers-01-run-20261201)
[![Rank](https://make.fun/badge/tiny-checkers-01-run-20261201/Dansam97/tiny-checkers/rank.svg)](https://make.fun/competitions/tiny-checkers-01-run-20261201)
[![Reward](https://make.fun/badge/tiny-checkers-01-run-20261201/Dansam97/tiny-checkers/reward.svg)](https://make.fun/competitions/tiny-checkers-01-run-20261201)

A 4 KB checkers engine in pure Python 3.13 stdlib. Iterative-deepening
alpha-beta to a fixed 12,000-node budget per move, with a transposition
table, killer moves, capture-only quiescence and a material + advancement
evaluation. Deterministic: fixed node budget, no clock, no randomness, no
model calls. It talks to the env at `MAKEFUN_ENV_URL` (`POST /game`,
`/move`).

Practice (local kit trials, 24 games each): Elo 939 and 856 on trial-0/1 —
48-game pooled Elo 896, 6W-34D-8L against the house ladder.

Built for [make.fun](https://make.fun/?ref=p62m1pd8).
