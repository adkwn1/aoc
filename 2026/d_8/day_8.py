#!/usr/bin/python3
# edit the line above to the appropriate path if required

from math import isqrt


# def solve(seed:str, start:int, length:int):
#     i = 0
#     while len(seed) < (start + length):
#         s = seed[i:2*i+1]
#         seed = seed + s[::-1]
#         i += 1

#     return seed[start-1:start+length-1]


def chars_in_first(k):
    return k * (k + 1) // 2


def getChar(n, seed):
    L = len(seed)
    while n >= L:
        m = n - L
        # SUM(1 to k) = k(k + 1)/2
        # k = (-b + sqrt(b^2 - 4ac)) / 2a
        # k(k + 1) - 2m = 0
        k = (-1 + isqrt(1 + 8*m))//2
        depth = m - chars_in_first(k)

        # next n = [(k + 1) - 1] + [(k + 1) - 1] - depth
        n = 2*k - depth

    return seed[n]


def solve(seed:str, start:int, length:int, offset:int=0):
    res = []
    for i in range(length):
        res.append(getChar(start+offset+i-1, seed))
    
    return(''.join(res))
    

if __name__ == "__main__":
    with open("input.txt", "r") as file:
        s, st, l = file.read().splitlines()

    seed = s.split(":")[-1].strip()
    start = int(st.split(":")[-1].strip())
    length = int(l.split(":")[-1].strip())

    #print(solve(seed, start, length))
    print(solve(seed, start, length))
    print(solve(seed, start, length, 100_000_000_000_000))
