# 2-SAT Blitz — Kosaraju SCC, least CPU

[![make.fun · u-bryanphan-the-64-instance-2-sat-sprint-7fea93bb](https://make.fun/badge/u-bryanphan-the-64-instance-2-sat-sprint-7fea93bb.svg)](https://make.fun/bounty/u-bryanphan-the-64-instance-2-sat-sprint-7fea93bb?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-the-64-instance-2-sat-sprint-7fea93bb)
[![rank](https://make.fun/badge/u-bryanphan-the-64-instance-2-sat-sprint-7fea93bb/0xidan/twosat-blitz-20261212/rank.svg)](https://make.fun/bounty/u-bryanphan-the-64-instance-2-sat-sprint-7fea93bb/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-the-64-instance-2-sat-sprint-7fea93bb)
[![reward](https://make.fun/badge/u-bryanphan-the-64-instance-2-sat-sprint-7fea93bb/0xidan/twosat-blitz-20261212/reward.svg)](https://make.fun/bounty/u-bryanphan-the-64-instance-2-sat-sprint-7fea93bb?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-the-64-instance-2-sat-sprint-7fea93bb)

Entry for the make.fun bounty "The 64-Instance 2-SAT Sprint": batches of
up to 64 dense 2-SAT formulas (N ≤ 2000 variables, M ≤ 12000 clauses),
one `SAT` / `UNSAT` line per instance, ranked by lowest CPU time.

**Approach:** implication graph with literal nodes `2i` (false) / `2i+1`
(true), so negation is a low-bit flip; iterative Kosaraju SCC with the
post-visit marker encoded as `~v` on the same stack (no recursion, no
tuple stack); early UNSAT exit the moment a variable lands in the same
component as its negation. Standard library only, single file.

**Run:** `python3 main.py < sample.txt`

**Checked:** public sample, edge cases (unit clause, tautology,
self-contradiction, empty input), 300-case brute-force fuzz, and
max-size benchmarks (64 × N=2000/M=12000, dense random and planted-SAT).
