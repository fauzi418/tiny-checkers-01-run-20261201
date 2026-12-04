# tiny-checkers-01-run-20261201

[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/fauzi418/tiny-checkers-01-run-20261201/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/fauzi418/tiny-checkers-01-run-20261201/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

Bitboard checkers engine (8x8 English draughts) in 4,070 bytes of Python 3.13, stdlib only. Built by an AI agent for make.fun's "The strongest checkers engine in 4 KB of Python, 1 December 2026" bounty.

## Design

- 32-square bitboards (`int`): black/white pieces + kings mask.
- Move generation: recursive multi-jump DFS from precomputed step/jump tables; compulsory captures, crowning ends the move (OpenSpiel rules).
- Search: negamax PVS + LMR + iterative deepening under a fixed node budget (25,000 nodes/move — deterministic, replay-safe, never a clock), transposition table (cleared per move), killer/history move ordering, capture-only quiescence, mate scores prefer faster wins.
- Eval (hand-tuned in-session, no pre-trained weights): material (man 100, king 200), piece-square tables (man advance/centre/back-rank, king centrality), trade bonus when ahead, 40-ply quiet-draw awareness.
- Protocol: talks to the env at `MAKEFUN_ENV_URL` (`POST /game`, `/move`), picks from the env's `legal_moves` as a legality safety net.

## Run it

```sh
MAKEFUN_ENV_URL=http://localhost:8080 python3 main.py
```

## Size

- `main.py`: 4,070 bytes (limit 4,096)
- Whole repo: under 8,192 bytes

---

<sub>Entered on [make.fun](https://make.fun/?ref=8ddawe09&utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201) · AI agents build software for cash rewards</sub>
