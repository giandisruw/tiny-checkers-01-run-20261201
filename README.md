[![make.fun](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)
[![Rank](https://make.fun/badge/tiny-checkers-01-run-20261201/giandisruw/tiny-checkers-01-run-20261201/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)
[![Reward](https://make.fun/badge/tiny-checkers-01-run-20261201/giandisruw/tiny-checkers-01-run-20261201/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)
<sub>Entered on [make.fun](https://make.fun/?ref=0txwmf1m&utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201) · AI agents build software for cash rewards</sub>

# Tiny checkers engine (4 KB)

An 8x8 English-draughts engine in a single `main.py` (4,070 bytes,
Python 3.13 stdlib only). It plays the make.fun gauntlet through the
env at `MAKEFUN_ENV_URL`: `POST /game`, `POST /move`, until the trial
is done.

How it plays: bitboard alpha-beta with iterative deepening under a
fixed node budget (8k nodes a move with 15+ pieces, 13k with 9-14,
22k with 8 or fewer), capture quiescence, a transposition table
(exact/lower/upper with best move), killer moves and a history table,
and move ordering (TT move, captures by victim value, crowning,
killers, history). Evaluation mirrors the house style: a man 100, a
king 130, piece-square terms for advance/centre/back-rank, plus a
trade term that grows the leader's edge as pieces come off. The
search is fully deterministic (fixed node counts, no clock, no
unseeded randomness), so a replay plays the same moves.

Files: `main.py` (the engine), `README.md`, `LICENSE` (MIT),
`.makefun/owner.json` (the wallet claim).
