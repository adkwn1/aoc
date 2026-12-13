#!/usr/bin/python3
# edit the line above to the appropriate path if required
#
# Edge-based Hamiltonian cycle search (no solve() pre-pass needed).
# Every non-# cell is a node, every pair of adjacent non-# cells is an edge.
# A loop through every cell = every node has exactly 2 "on" edges and the
# on-edges form a single cycle.
#
# Rules used while searching:
#   - a cell with 2 on-edges -> all its other edges are off
#   - a cell whose on + unknown edges == 2 -> all its unknown edges are on
#   - a cell with > 2 on-edges or < 2 possible edges -> dead end
#   - joining two path ends that would close a loop early -> dead end,
#     and an unknown edge between the two ends of one path is forced off
# Changes are recorded on a trail and undone on backtrack (no board copies).

import sys

with open("input.txt", "r") as file:
    BOARD = [[c for c in r] for r in file.read().splitlines()]

L = len(BOARD)
W = len(BOARD[0])

EXITS = {"|": {(-1, 0), (1, 0)},
         "-": {(0, -1), (0, 1)},
         "F": {(1, 0), (0, 1)},
         "7": {(0, -1), (1, 0)},
         "L": {(-1, 0), (0, 1)},
         "J": {(0, -1), (-1, 0)}}

SYMBOL = {frozenset(v): k for k, v in EXITS.items()}

BASE_COST = {"|": 2,
             "-": 3,
             "F": 5,
             "7": 7,
             "L": 11,
             "J": 13}

DIRS = [(-1, 0), (1, 0), (0, -1), (0, 1)]

# ---- graph -----------------------------------------------------------------
CELLS = [(r, c) for r in range(L) for c in range(W) if BOARD[r][c] != "#"]
N = len(CELLS)
ID = {cell: i for i, cell in enumerate(CELLS)}

EDGE_A = []         # edge -> cell id
EDGE_B = []         # edge -> cell id
EDGE_AT = {}        # (cell id, direction) -> edge
ADJ = [[] for _ in range(N)]    # cell id -> edges

for (r, c), i in ID.items():
    for dr, dc in ((1, 0), (0, 1)):
        j = ID.get((r+dr, c+dc))
        if j is not None:
            e = len(EDGE_A)
            EDGE_A.append(i)
            EDGE_B.append(j)
            EDGE_AT[(i, (dr, dc))] = e
            EDGE_AT[(j, (-dr, -dc))] = e
            ADJ[i].append(e)
            ADJ[j].append(e)

BETWEEN = {}
for e in range(len(EDGE_A)):
    BETWEEN[(EDGE_A[e], EDGE_B[e])] = e
    BETWEEN[(EDGE_B[e], EDGE_A[e])] = e

# ---- search state ------------------------------------------------------------
state = [None] * len(EDGE_A)        # None = unknown, 1 = on, 0 = off
on = [0] * N                        # on-edges per cell
unknown = [len(ADJ[i]) for i in range(N)]
end = list(range(N))                # for a path end: the cell at its other end
size = [1] * N                      # for a path end: number of cells on the path
trail = []                          # (list, index, old value) for undo


def put(arr:list, i:int, value) -> None:
    trail.append((arr, i, arr[i]))
    arr[i] = value


def undo(mark:int) -> None:
    while len(trail) > mark:
        arr, i, old = trail.pop()
        arr[i] = old


def setEdge(e:int, value:int, queue:list) -> bool:
    if state[e] is not None:
        return state[e] == value

    u, v = EDGE_A[e], EDGE_B[e]
    put(state, e, value)
    put(unknown, u, unknown[u] - 1)
    put(unknown, v, unknown[v] - 1)
    queue.append(u)
    queue.append(v)
    if value == 0:
        return True

    put(on, u, on[u] + 1)
    put(on, v, on[v] + 1)
    if on[u] > 2 or on[v] > 2:
        return False

    a, b = end[u], end[v]
    if a == v:                      # u and v are the two ends of one path
        return size[u] == N         # closing the loop is fine only if it covers everything

    total = size[u] + size[v]
    put(end, a, b)
    put(end, b, a)
    put(size, a, total)
    put(size, b, total)

    # the new path's two ends must not be joined directly unless that finishes the loop
    e2 = BETWEEN.get((a, b))
    if e2 is not None and total < N and state[e2] is None:
        return setEdge(e2, 0, queue)

    return True


def propagate(queue:list) -> bool:
    while queue:
        i = queue.pop()
        if on[i] > 2 or on[i] + unknown[i] < 2:
            return False
        if unknown[i] == 0:
            continue
        if on[i] == 2:
            fill = 0
        elif on[i] + unknown[i] == 2:
            fill = 1
        else:
            continue
        for e in ADJ[i]:
            if state[e] is None and not setEdge(e, fill, queue):
                return False
    return True


def pickEdge() -> int|None:
    # an unknown edge at a path end with the fewest choices (fails fastest)
    best, bestUnknown = None, 5
    for i in range(N):
        if unknown[i] and on[i] == 1 and unknown[i] < bestUnknown:
            best, bestUnknown = i, unknown[i]
            if bestUnknown == 2:
                break
    if best is None:
        for i in range(N):
            if unknown[i]:
                best = i
                break
    if best is None:
        return None
    for e in ADJ[best]:
        if state[e] is None:
            return e


def getPrintTime(s:str, r:int, c:int):
    return BASE_COST.get(s)*(1 + r + 1000*c)


def getBoard() -> list:
    board = [row[:] for row in BOARD]
    for (r, c), i in ID.items():
        dirs = frozenset(d for d in DIRS if (i, d) in EDGE_AT and state[EDGE_AT[(i, d)]] == 1)
        board[r][c] = SYMBOL[dirs]
    return board


def getPrice(board:list) -> int:
    return sum(getPrintTime(board[r][c], r, c) for r, c in CELLS)


solutions = []


def search() -> None:
    e = pickEdge()
    if e is None:
        board = getBoard()
        solutions.append((getPrice(board), board))
        return

    for value in (1, 0):
        mark = len(trail)
        queue = []
        if setEdge(e, value, queue) and propagate(queue):
            search()
        undo(mark)


def hamiltonian() -> int|None:
    # fixed pipes: their exits are on, every other side is off
    queue = []
    for (r, c), i in ID.items():
        s = BOARD[r][c]
        if s == ".":
            continue
        for d in DIRS:
            e = EDGE_AT.get((i, d))
            if d in EXITS[s]:
                if e is None or not setEdge(e, 1, queue):
                    return None
            elif e is not None and not setEdge(e, 0, queue):
                return None

    if not propagate(queue + list(range(N))):
        return None

    search()
    if not solutions:
        return None

    if len(solutions) > 1:
        print(f"{len(solutions)} loops found, using the cheapest")

    price, board = min(solutions, key=lambda s: s[0])
    for r in range(L):
        BOARD[r] = board[r]
    return price


if __name__ == "__main__":
    sys.setrecursionlimit(100000)
    print(hamiltonian())
