#!/usr/bin/python3
# edit the line above to the appropriate path if required


with open("input.txt", "r") as file:
    INST = file.read().splitlines()


def solve(lines:list[str], seed:int):
    acc = seed
    for line in lines:
        _, inst = line.split(" = ")
        if "if" in inst:
            inst += " else acc"

        acc = eval(inst)
    
    return acc

                            
if __name__ == "__main__":
    p1 = solve(INST, 2026) 
    print(p1)
    