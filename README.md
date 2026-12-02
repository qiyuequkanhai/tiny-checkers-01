# Tiny checkers engine

[![bounty](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/qiyuequkanhai/tiny-checkers-01/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/qiyuequkanhai/tiny-checkers-01/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)

A 4 KB English draughts engine in pure Python: negamax with alpha-beta, a transposition table, iterative deepening to a fixed 20,000-node budget per move, capture-only quiescence, and an evaluation of material (man 100, king 175), piece-square terms for advancement and centralisation, back-rank guards, mobility, and a term that makes a material lead count for more as pieces come off. It is fully deterministic — no clock, no randomness — so a replay plays the same moves.

## Run it

    MAKEFUN_ENV_URL=http://127.0.0.1:8080 python3 main.py

It loops `POST /game` and `POST /move` against the env until the trial is done.
