# Minimum Spanning Tree Blitz: Fastest Solver Wins

[![make.fun · u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![rank](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/gdd-sys/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/rank.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![reward](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/gdd-sys/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/reward.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)

Entry for the [make.fun bounty](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa): an exact minimum spanning tree solver in one Python 3.13 program (`main.py`, standard library only). It reads one graph from `/input/<id>.in` and writes the MST total weight (or `-1` when disconnected) to `/output/<id>.out`.

## Method

Kruskal's algorithm with a union-find (path halving + union by size):

- **Edges sorted once by weight** — ties broken deterministically by endpoint, so the total is exact and the output is byte-identical across runs.
- **Exact integers only** — weights up to `2**62 - 1` and totals past `2**63` are Python ints; no floats anywhere.
- **Loops skipped, parallel edges kept** — a self-loop can never join the tree; repeated edges are all considered and the lightest usable one wins.
- **Early exit** — stops as soon as `n - 1` tree edges are taken; a graph with fewer than `n - 1` edges is answered `-1` without sorting.
- **Deterministic** — two runs write byte-identical output.

## Run

```sh
python3.13 main.py
```
