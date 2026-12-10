"""Fast exact shortest-path solver for grid mazes.

Reads the batch of mazes from the only .in file in /input (or the
directory named by MAZE_INPUT_DIR) and writes one answer per maze to
/output/<id>.out (or MAZE_OUTPUT_DIR).  Each answer is the minimum
number of 4-directional steps from 'S' to 'E', or -1 if unreachable.

Method: bidirectional breadth-first search over a flat grid padded
with a border of walls, so neighbour checks never need bounds tests.
The search expands the smaller frontier layer by layer from 'S' and
from 'E' at once, which prunes the search sharply on open grids and
on mazes where one end is shut inside a small pocket.  Input is
parsed in bulk and each grid row is built with a single C-level
bytes translation.  Standard library only.
"""

import os
from collections import deque

# Translation table: '#' -> 1 (wall), every other byte -> 0 (open).
_TAB = bytearray(b"\x00" * 256)
_TAB[35] = 1  # ord('#')
TRANS = bytes(_TAB)


def solve_maze(rows, R, C):
    """Shortest S->E distance in one maze given as a list of bytes rows."""
    W = C + 2
    N = (R + 2) * W
    # Flat padded grid: 1 = wall, 0 = open. Border rows/cols are walls.
    wall = bytearray(b"\x01" * N)
    s = -1
    e = -1
    for r in range(R):
        row = rows[r]
        base = (r + 1) * W + 1
        wall[base:base + C] = row.translate(TRANS)
        j = row.find(83)  # ord('S')
        if j >= 0:
            s = base + j
        j = row.find(69)  # ord('E')
        if j >= 0:
            e = base + j
    if s == e:  # defensive: spec says S and E differ, but 0 is the answer if not
        return 0
    df = [-1] * N
    db = [-1] * N
    df[s] = 0
    db[e] = 0
    qf = deque([s])
    qb = deque([e])
    while qf and qb:
        # Expand the smaller frontier one layer, from whichever end it is.
        if len(qf) <= len(qb):
            dc, do, qc = df, db, qf
        else:
            dc, do, qc = db, df, qb
        for _ in range(len(qc)):
            cur = qc.popleft()
            d = dc[cur] + 1
            nb = cur - W
            if not wall[nb] and dc[nb] < 0:
                if do[nb] >= 0:
                    return d + do[nb]
                dc[nb] = d
                qc.append(nb)
            nb = cur + W
            if not wall[nb] and dc[nb] < 0:
                if do[nb] >= 0:
                    return d + do[nb]
                dc[nb] = d
                qc.append(nb)
            nb = cur - 1
            if not wall[nb] and dc[nb] < 0:
                if do[nb] >= 0:
                    return d + do[nb]
                dc[nb] = d
                qc.append(nb)
            nb = cur + 1
            if not wall[nb] and dc[nb] < 0:
                if do[nb] >= 0:
                    return d + do[nb]
                dc[nb] = d
                qc.append(nb)
    return -1


def main():
    in_dir = os.environ.get("MAZE_INPUT_DIR") or "/input"
    out_dir = os.environ.get("MAZE_OUTPUT_DIR") or "/output"
    names = sorted(f for f in os.listdir(in_dir) if f.endswith(".in"))
    name = names[0]
    with open(os.path.join(in_dir, name), "rb") as f:
        toks = f.read().split()
    t = int(toks[0])
    pos = 1
    out = []
    for _ in range(t):
        R = int(toks[pos])
        C = int(toks[pos + 1])
        pos += 2
        rows = toks[pos:pos + R]
        pos += R
        out.append(str(solve_maze(rows, R, C)))
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, name[:-3] + ".out"), "w") as f:
        f.write("\n".join(out) + "\n")


if __name__ == "__main__":
    main()
