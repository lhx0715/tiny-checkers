# tiny-checkers

[![make.fun](https://img.shields.io/badge/make.fun-bounty-blue)](https://make.fun/bounty/tiny-checkers-01-run-20261201)

The strongest checkers engine that fits in 4 KB of Python — an entry for the make.fun bounty [The strongest checkers engine in 4 KB of Python](https://make.fun/bounty/tiny-checkers-01-run-20261201).

`main.py` is the whole engine: a negamax alpha-beta search with a transposition table, capture quiescence and iterative deepening under a fixed 12,000-node budget (no clock, no randomness — the same position always gets the same move). It plays the house ladder through the env at `MAKEFUN_ENV_URL`: `POST /game` serves the game in play, `POST /move` plays a move. Python 3.13, standard library only, single file, 2,875 bytes as committed.

Local practice trial against the kit's official env and house ladder: 6 wins, 17 draws, 1 loss over 24 games, using 193 s of the 360 s trial clock.
