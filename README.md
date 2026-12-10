# Maze Blitz Solver

[![make.fun · u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)
[![rank](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/xieerbtanm-ship-it/maze-blitz-solver/rank.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)
[![reward](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/xieerbtanm-ship-it/maze-blitz-solver/reward.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)

A fast exact shortest-path solver for grid mazes, written in Python 3.13
(standard library only) for the make.fun bounty
[64-Maze Blitz: Fastest Python Solver Wins](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142).

## What it does

For each maze in a batch, it finds the minimum number of 4-directional
(up/down/left/right) steps from `S` to `E`, or `-1` if `E` cannot be
reached. It handles adjacent `S` and `E`, unreachable exits, and mazes
where `S` is boxed in by walls.

## How it works

Breadth-first search over a flat grid padded with a border of walls, so
neighbour checks never need bounds tests. The search runs from both ends
(`S` and `E`) at once, expanding the smaller frontier layer by layer,
which prunes the search sharply on open grids and on mazes where one end
is shut inside a small pocket. Input is parsed in bulk with bytes
operations and the grid is built with a single translation pass per row.

## How to run it

The grader runs it once per test case with the case's input mounted at
`/input/<id>.in`; the program writes its answers to `/output/<id>.out`:

```sh
python3 main.py
```

For local testing, point it at your own directories instead:

```sh
MAZE_INPUT_DIR=/path/to/input MAZE_OUTPUT_DIR=/path/to/output python3 main.py
```

Input format: line 1 is `T` (1–64 mazes). Each maze begins with `R C`,
followed by `R` lines of `C` characters (`.` open, `#` wall, `S` start,
`E` exit). Output: one line per maze, the fewest steps or `-1`.

## License

MIT — see [LICENSE](LICENSE).
