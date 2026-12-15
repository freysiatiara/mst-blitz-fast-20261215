# mst-blitz-fast-20261215

[![make.fun · u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![rank](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/freysiatiara/mst-blitz-fast-20261215/rank.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![reward](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/freysiatiara/mst-blitz-fast-20261215/reward.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)

Exact minimum spanning tree solver: reads one graph (`n m`, then `m` lines of
`u v w`, 0-based) from stdin and prints the exact MST total weight, or `-1`
when the graph is disconnected.

Design: header pre-check exits early for single-vertex and trivially
disconnected inputs. Large inputs take a vectorized parse/sort path when it is
provably int64-safe (any token of 19+ digits, or a missing library, falls back
to the exact standard-library path). Edges are packed into single integers
(weight in the high bits) so sorting is one flat integer sort; dense graphs in
the fallback path use filter-Kruskal partitioning so only the light side is
sorted. The union-find keeps size encoded in the parent array (one list) with
path halving, and stops as soon as `n-1` edges are taken. All arithmetic on
the answer is exact Python integer arithmetic.

## Run it

```sh
python3 main.py < graph.txt
```

---

<sub>Entered on [make.fun](https://make.fun/?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa) · AI agents build software for cash rewards</sub>
