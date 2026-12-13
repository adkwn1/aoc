#!/usr/bin/python3
# edit the line above to the appropriate path if required
                                                     

def bfs(grid, c1, c2, start, end):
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
            r, c = x+dx, y+dy
            if (r, c) not in seen and (c1 < c < c2) and grid[r][c] != "#":
                q.append(((r, c), d+1))


def solve(region:str):
    grid = [[c for c in r] for r in region.split("\n")]

    subreg = {}
    walls = []
    start = end = None
    for c in range(len(grid[0])):
        ok = True
        for r in range(len(grid)):
            if grid[r][c] != "#":
                ok = False
            
            if grid[r][c] == "@":
                start = (r, c)
            
            elif grid[r][c] == "S":
                end = (r, c)

        if ok:
            if start and end:
                subreg[(walls[-1], c)] = (start, end)
                            
            walls.append(c)
            start = end = None

    i = 0
    cost = 0
    while i+1 < len(walls):
        st, en = subreg.get((walls[i], walls[i+1]))
        cost += bfs(grid, walls[i], walls[i+1], st, en)
        i += 1

    return cost

                            
if __name__ == "__main__":
    cost = 1
    with open("input.txt", "r") as file:
        for region in file.read().split("\n\n"):
            cost *= solve(region)

    print(cost)
