#!/usr/bin/python3
# edit the line above to the appropriate path if required
                                                     
def prune(edges:dict, nodes:list):
    for n in nodes:
        for v in edges.values():
            if n in v:
                v.remove(n)
        del edges[n]

    return edges


def solve(edges:dict):
    while len(edges) > 1:
        nodes = []
        for k, v in edges.items():
            if len(v) <= 3:
                nodes.append(k)
        edges = prune(edges, nodes)

    return next(iter(edges))


def get_dist(edges:dict, start:str, end:str):
    q = [(start, 0)]
    visited = set()

    while q:
        curr, dist = q.pop(0)
        if curr == end:
            return dist
        if curr in visited:
            continue
        
        visited.add(curr)
        for v in edges.get(curr):      
            q.append((v, dist + 1))

    return 0


def manhattan_dist(a, b) -> int:
    return abs(a[0]-b[0]) + abs(a[1]-b[1])


def get_diamond(c, dist) -> set:
    coords = set()
    for x in range(c[0]-dist, c[0]+dist+1):
        for y in range(c[1]-dist, c[1]+dist+1):
            coords.add((x, y))
    
    return coords


def solve2(edges:dict):
    A = (47, 30)
    B = (29, 59)
    C = (56, 35)

    corners = set()
    for v, e in edges.items():
        if len(e) == 2:
            corners.add(v)

    corner_sets = {}
    for c in list(corners):
        corner_sets[c] = set()
        dA = get_dist(edges, "1", c)
        dB = get_dist(edges, "2", c)
        dC = get_dist(edges, "3", c)
        diamond_set = get_diamond(A, dA) & get_diamond(B, dB) & get_diamond(C, dC)
        for x, y in diamond_set:
            if (manhattan_dist((x, y), A) == dA) and (manhattan_dist((x, y), B) == dB) and (manhattan_dist((x, y), C) == dC):
                corner_sets[c].add((x, y))

    side_dist = get_dist(edges, "112", "451")
    X1 = None
    X2 = None

    for x, y in corner_sets.get("112"):
        for a, b in corner_sets.get("451"):
            if x==a or y==b and manhattan_dist((x, y), (a, b)) == side_dist:
                X1 = (x, y)
                X2 = (a, b)

    dA = get_dist(edges, "1", "2026")
    dB = get_dist(edges, "2", "2026")
    dC = get_dist(edges, "3", "2026")
    diamond_set = get_diamond(A, dA) & get_diamond(B, dB) & get_diamond(C, dC)
    possibles = set()
    for x, y in diamond_set:
        if (manhattan_dist((x, y), A) == dA) and (manhattan_dist((x, y), B) == dB) and (manhattan_dist((x, y), C) == dC):
            possibles.add((x, y))

    for x, y in possibles:
        if (manhattan_dist((x, y), X1) == get_dist(edges, "2026", "112")) and (manhattan_dist((x, y), X2) == get_dist(edges, "2026", "451")):
            print(x, y)

    return None        
          
                            
if __name__ == "__main__":
    with open("input.txt", "r") as file:
        edges = {}
        for line in file:
            v, e = line.split("-")
            edges[v] = edges.get(v, []) + [_.strip() for _ in e.split(",")]
            for u in e.split(","):
                edges[u.strip()] = edges.get(u.strip(), []) + [v]

    #print(f"Part 1: {solve(edges.copy())}")
    print(f"Part 2: {solve2(edges)}")
