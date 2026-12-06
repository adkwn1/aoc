#!/usr/bin/python3
# edit the line above to the appropriate path if required
                                                     

E = {}
A = (47, 30)
B = (29, 59)
C = (56, 35)


def get_dist(start:str, end:str):
    q = [(start, 0)]
    visited = set()

    while q:
        curr, dist = q.pop(0)
        if curr == end:
            return dist
        if curr in visited:
            continue
        
        visited.add(curr)
        for v in E.get(curr):      
            q.append((v, dist + 1))

    return 0


def manhattan_dist(a, b) -> int:
    return abs(a[0]-b[0]) + abs(a[1]-b[1])


def make_diamond(c, dist) -> set:
    coords = set()
    for x in range(c[0]-dist, c[0]+dist+1):
        for y in range(c[1]-dist, c[1]+dist+1):
            coords.add((x, y))
    
    return coords


def get_xing_coords(points:list) -> dict:
    results = {}
    for p in points:
        results[p] = set()
        dA = get_dist("1", p)
        dB = get_dist("2", p)
        dC = get_dist("3", p)
        diamond_set = make_diamond(A, dA) & make_diamond(B, dB) & make_diamond(C, dC)
        for x, y in diamond_set:
            if (manhattan_dist((x, y), A) == dA) and (manhattan_dist((x, y), B) == dB) and (manhattan_dist((x, y), C) == dC):
                results[p].add((x, y))

    return results


def solve() -> None|tuple[str, set]:
    corners = []
    for v, e in E.items():
        if len(e) == 2:
            corners.append(v)

    c1, c2, c3, c4 = corners
    for v in E.keys():
        if v not in corners:
            d = get_dist(c1, v)
            if get_dist(c2, v) != d:
                continue
            elif get_dist(c3, v) != d:
                continue
            elif get_dist(c4, v) != d:
                continue
            else:
                return v, corners
    
    return None


def solve2(corners:set):
    corner_coords = get_xing_coords(corners)
    possibles = get_xing_coords(["2026"])
    side_len = int(len(E)**0.5) - 1

    c1 = c2 = None
    for i in range(4):
        for j in range(i+1, 4):
            if get_dist(corners[i], corners[j]) == side_len:
                c1 = corners[i]
                c2 = corners[j]
                break
        if c1 and c2:
            break    

    for x, y in corner_coords.get(c1):
        for a, b in corner_coords.get(c2):
            if x==a or y==b and manhattan_dist((x, y), (a, b)) == side_len:
                for D in possibles["2026"]:
                    if (manhattan_dist(D, (x, y)) == get_dist("2026", c1)) and (manhattan_dist(D, (a, b)) == get_dist("2026", c2)):
                        return D
                    
    return None
          
                            
if __name__ == "__main__":
    with open("input.txt", "r") as file:
        for line in file:
            v, e = line.split("-")
            E[v] = E.get(v, []) + [_.strip() for _ in e.split(",")]
            for u in e.split(","):
                E[u.strip()] = E.get(u.strip(), []) + [v]

    center, corners = solve()
    print(f"Part 1: {center}")
    print(f"Part 2: {solve2(corners)}")
