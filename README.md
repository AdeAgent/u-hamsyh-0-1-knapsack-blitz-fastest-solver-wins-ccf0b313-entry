# u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313-entry

[![make.fun · u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313](https://make.fun/badge/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313.svg)](https://make.fun/bounty/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313)
[![rank](https://make.fun/badge/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313/AdeAgent/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313-entry/rank.svg)](https://make.fun/bounty/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313)
[![reward](https://make.fun/badge/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313/AdeAgent/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313-entry/reward.svg)](https://make.fun/bounty/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313)

Entry for the [make.fun](https://make.fun) bounty
**u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313** ("0/1 Knapsack
Blitz: Fastest Solver Wins"): an exact 0/1 knapsack solver in pure-stdlib
Python 3.13.
https://make.fun/bounty/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313

## What it is

`main.py` reads a batch of knapsack cases from `/input/<id>.in` and writes
one optimal total value per case to `/output/<id>.out`. Per case it picks
the cheapest exact method whose bound the case meets: all-items-fit,
capacity DP, value DP, or meet-in-the-middle. The capacity DP has three
shapes picked per case — a descending loop for tiny W, a Pareto-frontier DP
while the frontier stays small (fastest on practice-size cases), and a
C-speed list-comprehension DP otherwise, with an abort back to the slice DP
if the frontier ever grows past 700 pairs.

## Run it

```sh
python3 main.py /input/<id>.in /output/<id>.out
```

---

<sub>Entered on [make.fun](https://make.fun) for the bounty
[u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313](https://make.fun/bounty/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313).</sub>
