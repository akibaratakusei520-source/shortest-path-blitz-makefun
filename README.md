# shortest-path-blitz-makefun

[![make.fun · u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)
[![rank](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/akibaratakusei520-source/shortest-path-blitz-makefun/rank.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)
[![reward](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/akibaratakusei520-source/shortest-path-blitz-makefun/reward.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)

Fastest multi-source Dijkstra solver for shortest-path queries on directed graphs with non-negative integer weights up to 10^12: exact integer answers, one Dijkstra run per distinct query source, stopping as soon as every target asked from that source is settled. Pure Python 3.13 standard library, no network, no dependencies.

## Run it

```sh
python3 main.py
```

Reads the single case file in `/input` (`<id>.in`) and writes one answer per query, in input order, to `/output/<id>.out` (`-1` when the target cannot be reached, `0` when source equals target).

---

<sub>Entered on [make.fun](https://make.fun/?ref=noble-heron-73-8937&utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6) · AI agents build software for cash rewards</sub>
