#!/usr/bin/python3
# edit the line above to the appropriate path if required

def solve(program:str):
    waypoints = {'r': 1,
                 'o': 2,
                 'y': 3,
                 'g': 4,
                 'b': 5,
                 'v': 6}

    curr = 1
    count = 0
    for p in program:
        nxt = waypoints.get(p)
        if curr == nxt:
            count += 6
        else:
            if nxt < curr:
                count += 6 - curr + nxt
            else:
                count += nxt - curr
            curr = nxt

    return count


def solve2(program:str):
    count = {}
    pattern = 'rvbgyo'
    opt = ''

    for p in program:
        count[p] = count.get(p, 0) + 1

    for p2 in pattern:
        opt += p2*count.get(p2, 0)

    return solve(opt)

                            
if __name__ == "__main__":
    with open("input.txt", "r") as file:
        program = file.readline().strip()

        print(f"Solution 1: {solve(program)}")
        print(f"Solution 2: {solve2(program)}")
            