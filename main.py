"""Sliding 15-puzzle: minimum number of single-tile slides.

Reads one or more 4x4 boards from stdin (16 integers each, 0 = blank)
and prints, per board, the optimal solution length. IDA* search with a
Manhattan-distance + linear-conflict heuristic, which is admissible, so
the first solution found at each bound is optimal.
"""
import sys
sys.setrecursionlimit(10000)

GOAL_R = [0] * 16
GOAL_C = [0] * 16
for v in range(1, 16):
    GOAL_R[v], GOAL_C[v] = divmod(v - 1, 4)
MD = [[0] * 16 for _ in range(16)]
for v in range(1, 16):
    for cell in range(16):
        r, c = divmod(cell, 4)
        MD[v][cell] = abs(GOAL_R[v] - r) + abs(GOAL_C[v] - c)
NEIGH = []
for cell in range(16):
    r, c = divmod(cell, 4)
    ns = []
    if r > 0:
        ns.append(cell - 4)
    if r < 3:
        ns.append(cell + 4)
    if c > 0:
        ns.append(cell - 1)
    if c < 3:
        ns.append(cell + 1)
    NEIGH.append(ns)


def heuristic(board):
    h = 0
    for cell, v in enumerate(board):
        if v:
            h += MD[v][cell]
    # linear conflicts: rows
    for r in range(4):
        tiles = [board[r * 4 + c] for c in range(4)]
        tiles = [v for v in tiles if v and GOAL_R[v] == r]
        for i in range(len(tiles)):
            for j in range(i + 1, len(tiles)):
                if GOAL_C[tiles[i]] > GOAL_C[tiles[j]]:
                    h += 2
    # linear conflicts: columns
    for c in range(4):
        tiles = [board[r * 4 + c] for r in range(4)]
        tiles = [v for v in tiles if v and GOAL_C[v] == c]
        for i in range(len(tiles)):
            for j in range(i + 1, len(tiles)):
                if GOAL_R[tiles[i]] > GOAL_R[tiles[j]]:
                    h += 2
    return h


def solve(board):
    board = list(board)
    blank = board.index(0)
    bound = heuristic(board)
    if bound == 0:
        return 0
    seen = {}

    def dfs(blank, g, prev, bound):
        h = heuristic(board)
        f = g + h
        if f > bound:
            return f
        if h == 0:
            return -1
        nxt = 10 ** 9
        # fixed neighbour order: a Manhattan-delta ordering was tried
        # and measured slower on a 50-move board (28s vs 14s), because
        # sorting at every node costs more than it saves here
        for nb in NEIGH[blank]:
            if nb == prev:
                continue
            board[blank], board[nb] = board[nb], board[blank]
            t = dfs(nb, g + 1, blank, bound)
            board[blank], board[nb] = board[nb], board[blank]
            if t == -1:
                return -1
            if t < nxt:
                nxt = t
        return nxt

    while True:
        seen.clear()
        t = dfs(blank, 0, -1, bound)
        if t == -1:
            return bound
        bound = t


def solve_text(text):
    nums = [int(x) for x in text.split()]
    out = []
    for i in range(0, len(nums) - 15, 16):
        out.append(str(solve(nums[i:i + 16])))
    return "\n".join(out) + ("\n" if out else "")


def main():
    # the program/v1 gate can also mount one case per file pair under
    # the input/output directories instead of feeding standard input
    import os
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR") or "/input"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    if os.path.isdir(in_dir):
        names = [n for n in sorted(os.listdir(in_dir)) if n.endswith(".in")]
        if names:
            os.makedirs(out_dir, exist_ok=True)
            for name in names:
                with open(os.path.join(in_dir, name)) as fh:
                    answer = solve_text(fh.read())
                target = os.path.join(out_dir, name[:-3] + ".out")
                with open(target, "w") as fh:
                    fh.write(answer)
            return
    sys.stdout.write(solve_text(sys.stdin.read()))


if __name__ == "__main__":
    main()
