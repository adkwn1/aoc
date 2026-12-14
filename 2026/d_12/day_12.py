#!/usr/bin/python3
# edit the line above to the appropriate path if required
from itertools import combinations

RECURSE = {}
BASE_PATHS = {}
R_PATHS = {}


def bfs(grid, start, end):
    dirs = [(-1, 0), (0, 1), (1, 0), (0, -1)]
    q = [(start, 0)]
    seen = set()

    while q:
        curr, d = q.pop(0)
        if curr == end:
            return d

        if curr in seen:
            continue

        seen.add(curr)
        (x, y) = curr
        for (dx, dy) in dirs:
            r, c = x + dx, y + dy
            if 0 <= r < len(grid) and 0 <= c < len(grid[0]) and (r, c) not in seen and grid[r][c] != "#":
                q.append(((r, c), d+1))

    return None


with open("test.txt", "r") as file:
    for line in file.read().split("\n\n\n"):
        room, R, M = line.split("\n\n")
        room = room.split('"')[1]
        rec = [[c for c in r] for r in R.splitlines()]
        mun = [[c for c in r] for r in M.splitlines()]

        # all exits/entries are on the midpoint of each boundary
        rlim = len(mun)
        clim = len(mun[0])
        rmid = len(mun[0])//2
        cmid = len(mun)//2
        assert mun[0][cmid] == mun[rlim-1][cmid] == mun[rmid][0] == mun[rmid][clim-1] == ".", "Exits are not on the midpoints of each side"

        RECURSE[room] = rec
        BASE_PATHS[room] = {}

        for (start, end), (d1, d2) in zip((combinations([(rmid, 0), (rmid, clim-1), (rlim-1, cmid), (0, cmid)], 2)), combinations(["L", "R", "B", "T"], 2)):
            dist = bfs(mun, start, end)
            if dist:
                if (d1 == "R" and d2 == "B") or (d1 == "R" and d2 == "T"):
                    BASE_PATHS[room].update({f"{d2}-{d1}": dist})

                elif (d1 == "B" and d2 == "T"):
                    BASE_PATHS[room].update({f"{d1}-{d2}": dist})
                    BASE_PATHS[room].update({f"{d2}-{d1}": dist})

                else:
                    BASE_PATHS[room].update({f"{d1}-{d2}": dist})


def unfold():
    pass


def pathfinder(grid, s_room:str, e_room:str, dir:tuple[int, int]):
    pass


def solve():
    tier = 0
    s_room = "T"
    grid = RECURSE.get("T")
    
                            
if __name__ == "__main__":
    solve()
