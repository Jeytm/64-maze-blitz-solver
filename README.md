[![Competition](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)
[![Rank](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/Jeytm/64-maze-blitz-solver/rank.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)
[![Reward](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/Jeytm/64-maze-blitz-solver/reward.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)

# 64-Maze Blitz: Fastest Python Solver Wins

A fast Python 3.13 solver for batches of grid mazes, entered in the
[make.fun bounty](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142).

`main.py` reads the batch from `/input/<id>.in` and writes one line per maze
to `/output/<id>.out`: the fewest 4-directional steps from `S` to `E`, or `-1`
if `E` cannot be reached.

## How it works

- Each maze is flattened into one `bytes` object padded with a wall border,
  so every neighbour index is valid with no bounds checks.
- A `bytearray` marks walls and visited cells (walls pre-marked in C via
  `bytes.translate`), and a layer-by-layer BFS over a plain list queue costs
  one bytearray lookup per neighbour.
- A short probe BFS from `E` (max 256 pops) runs first: if `E` sits in a
  small walled pocket, the probe exhausts its component and answers `-1` at
  once instead of flooding the whole open area from `S`.

Standard library only, no network. Verified on all 3 public examples
(`ex1-brief`, `ex2-edges`, `p1-practice`) and against an independent naive
BFS on 300 random mazes. Practice test (212,000 cells): ~0.06 s wall time
locally, well inside the 0.75 s per-test cap.
