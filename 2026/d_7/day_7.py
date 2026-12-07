#!/usr/bin/python3
# edit the line above to the appropriate path if required

import re
import numpy as np
from scipy.sparse import coo_matrix
from scipy.sparse.linalg import lsqr

NUM = r'([+-]?\s*\d+(?:\.\d+)?)'
AT  = re.compile(rf'^(\w+) is at {NUM}\s*,\s*{NUM}$')
OFF = re.compile(rf'^(\w+) is {NUM}\s*,\s*{NUM} from (\w+)$')
BET = re.compile(r'^(\w+) is between (\w+) and (\w+)$')


def solve(lines):
    idx = {} 
    col = lambda n: idx.setdefault(n, len(idx))
    r, c, v, bx, by = [], [], [], [], []

    def add_row(coeffs, x, y):
        row = len(bx)
        for name, coef in coeffs:
            r.append(row); c.append(col(name)); v.append(coef)
        bx.append(x); by.append(y)

    for line in map(str.strip, lines):
        if not line:
            continue
        if m := AT.match(line):
            n, x, y = m.groups()
            add_row([(n, 1.0)], float(x), float(y))
        elif m := BET.match(line):
            n, p, q = m.groups()
            add_row([(n, 2.0), (p, -1.0), (q, -1.0)], 0.0, 0.0)
        elif m := OFF.match(line):
            n, dx, dy, ref = m.groups()
            add_row([(n, 1.0), (ref, -1.0)], float(dx), float(dy))
        else:
            raise ValueError(f"Unparsed rule: {line!r}")

    A = coo_matrix((v, (r, c)), shape=(len(bx), len(idx))).tocsr()
    bx, by = np.array(bx), np.array(by)

    x = lsqr(A, bx, atol=1e-14, btol=1e-14)[0]
    y = lsqr(A, by, atol=1e-14, btol=1e-14)[0]

    names = sorted(idx, key=idx.get)
    return {n: (int(x[i]), int(y[i])) for i, n in enumerate(names)}
  
           
if __name__ == "__main__":
    with open("input.txt", "r") as file:
        results = solve(file.read().splitlines())

    print(results.get("SHOVEL"))
    print(results.get("X"))
