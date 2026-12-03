#!/usr/bin/python3
# edit the line above to the appropriate path if required

def solve(grid:set):
    count1 = count2 = 0

    for u in grid:
        for v in grid:
            tlr, tlc = u
            trr, trc = v

            dx = trc - tlc
            dy = trr - tlr
            
            blr = tlr + dx
            blc = tlc - dy

            brr = trr + dx
            brc = trc - dy
            

            if (trc > tlc) and (trr >= tlr) and ((blr, blc) in grid) and ((brr, brc) in grid):
                if trr == tlr:
                    count1 += 1
                count2 +=1 
            
    print(f"Part 1: {count1}, Part 2: {count2}")

                            
if __name__ == "__main__":
    with open("input.txt", "r") as file:
        m = []
        for line in file:
            m.append(list(line.strip()))

        coords = []
        for r in range(len(m)):
            for c in range(len(m[0])):
                if m[r][c] == '#':  
                    coords.append((r, c))

        solve(set(coords))
                