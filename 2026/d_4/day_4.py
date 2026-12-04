#!/usr/bin/python3
# edit the line above to the appropriate path if required

def solve(barcode:str):
    char_set = set(barcode) - set("?")
    
    if len(char_set) <= 1:
        return 1
       
    for width in range(2, len(barcode)):
        done = True
        inst = {_: set() for _ in range(width)}
        for i in range(len(barcode)):
            if barcode[i] != "?":
                inst[i%width].add(barcode[i])

        for v in inst.values():
            if len(v) > 1:
                done = False
                break

        if done:
            return len(inst)

    return len(barcode)

    
if __name__ == "__main__":
    with open("input.txt", "r") as file:
        count1 = count2 = 0
        sol2 = []
        for line in file.read().splitlines():
            sol2.append(line)
            count1 += solve(line)

        count2 = solve("".join(sol2).strip())
        print(count1, count2)
        