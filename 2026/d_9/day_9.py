#!/usr/bin/python3
# edit the line above to the appropriate path if required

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

ENTRIES = {"|": {(-1, 0), (1, 0)},
           "-": {(0, -1), (0, 1)},
           "F": {(-1, 0), (0, -1)},
           "7": {(0, 1), (-1, 0)},
           "L": {(1, 0), (0, -1)},
           "J": {(0, 1), (1, 0)},
           ".": {(-1, 0), (1, 0), (0, -1), (0, 1)}}

OPP = {"|": {(0, -1), (0, 1)},
       "-": {(-1, 0), (1, 0)},
       "F": {(-1, 0), (0, -1)},
       "7": {(0, 1), (-1, 0)},
       "L": {(1, 0), (0, -1)},
       "J": {(0, 1), (1, 0)}}

BASE_COST = {"|": 2,
             "-": 3,
             "F": 5,
             "7": 7,
             "L": 11,
             "J": 13}

DIRS = [(-1, 0), (1, 0), (0, -1), (0, 1)]


def getPrintTime(s:str, r:int, c:int):
    return BASE_COST.get(s)*(1 + r + 1000*c)


def getTrace(r:int, c:int) -> set:
    traces = []
    for trace, ((x1, y1), (x2, y2)) in EXITS.items():
        in1 = (0 <= r+x1 < L) and (0 <= c+y1 < W) 
        in2 = (0 <= r+x2 < L) and (0 <= c+y2 < W)
        a = BOARD[r+x1][c+y1] if in1 else None
        b = BOARD[r+x2][c+y2] if in2 else None

        if not (a and b) or "#" in (a, b):
            continue

        (ox1, oy1), (ox2, oy2) = OPP.get(trace)
        op_in1 = (0 <= r+ox1 < L) and (0 <= c+oy1 < W) 
        op_in2 = (0 <= r+ox2 < L) and (0 <= c+oy2 < W)

        oa = BOARD[r+ox1][c+oy1] if op_in1 else None
        ob = BOARD[r+ox2][c+oy2] if op_in2 else None

        if (x1, y1) in ENTRIES.get(a) and (x2, y2) in ENTRIES.get(b):
            if (oa == "." or (ox1, oy1) not in ENTRIES.get(oa, ())) and \
               (ob == "." or (ox2, oy2) not in ENTRIES.get(ob, ())):
                traces.append(trace)

    if len(traces) == 1:
        return traces[0]
    
    else:
        return None
    
        
def solve():
    while True:
        count = 0
        price = 0
        for r in range(L):
            for c in range(W):
                if BOARD[r][c] == ".":
                    trace = getTrace(r, c)
                    if trace:
                        BOARD[r][c] = trace
                        count += 1

                elif BOARD[r][c] != "#":
                    price += getPrintTime(BOARD[r][c], r, c)

        if count == 0:
            break

    return price
    
                            
def getOptions(r:int, c:int):
    if BOARD[r][c] != ".":
        return {BOARD[r][c]}

    options = set()
    for trace, exits in EXITS.items():
        ok = True
        for dx, dy in exits:
            nr, nc = r+dx, c+dy
            if not (0 <= nr < L and 0 <= nc < W) or BOARD[nr][nc] == "#":
                ok = False

        if ok:
            options.add(trace)

    return options


def propagate(options:dict, queue:list):
    fixed = []
    while queue:
        r, c = queue.pop()
        for dx, dy in DIRS:
            nr, nc = r+dx, c+dy
            if (nr, nc) not in options:
                continue

            on = any((dx, dy) in EXITS[p] for p in options[(r, c)])
            off = any((dx, dy) not in EXITS[p] for p in options[(r, c)])

            keep = set()
            for q in options[(nr, nc)]:
                if (dx, dy) in ENTRIES[q] and on:
                    keep.add(q)

                elif (dx, dy) not in ENTRIES[q] and off:
                    keep.add(q)

            if keep != options[(nr, nc)]:
                if not keep:
                    return None
                
                options[(nr, nc)] = keep
                queue.append((nr, nc))
                if len(keep) == 1:
                    fixed.append((nr, nc))

    return fixed


def closesEarly(options:dict, starts:list):
    seen = set()
    for start in starts:
        if start in seen or len(options[start]) != 1:
            continue
        
        seen.add(start)
        length = 1

        for d in EXITS[next(iter(options[start]))]:
            r, c = start
            while True:
                r, c = r+d[0], c+d[1]
                if (r, c) == start:
                    return length < len(options)
                
                if len(options[(r, c)]) != 1:
                    break

                seen.add((r, c))
                length += 1
                back = (-d[0], -d[1])
                d = [e for e in EXITS[next(iter(options[(r, c)]))] if e != back][0]

    return False


def hamiltonian():
    cells = [(r, c) for r in range(L) for c in range(W) if BOARD[r][c] != "#"]
    options = {(r, c): getOptions(r, c) for r, c in cells}

    if propagate(options, list(cells)) is None or closesEarly(options, cells):
        return None

    stack = [options]
    while stack:
        options = stack.pop()
        open_cells = [cell for cell in cells if len(options[cell]) > 1]

        if not open_cells:
            price = 0
            for r, c in cells:
                BOARD[r][c] = next(iter(options[(r, c)]))
                price += getPrintTime(BOARD[r][c], r, c)
            return price
          
        cell = min(open_cells, key=lambda x: len(options[x]))
        for trace in options[cell]:
            child = {k: set(v) for k, v in options.items()}
            child[cell] = {trace}
            fixed = propagate(child, [cell])

            if fixed is not None and not closesEarly(child, [cell] + fixed):
                stack.append(child)

    return None


if __name__ == "__main__":
    print(solve())
    print(hamiltonian())
