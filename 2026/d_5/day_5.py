#!/usr/bin/python3
# edit the line above to the appropriate path if required

                                         
def press(b:str, num:int) -> int:
    if b[1:-1] == "bksp":
        return num//10

    elif b[1:-1] == "oct":
        return int(oct(num)[2:])

    elif b[1] == "*":
        return num*int(b[2:-1])
    
    elif b[1] == "/":
        return num//int(b[2:-1])
    
    elif b[2] == "-":
        return int(str(num).replace(b[1], b[-2]))
        
    else:
        return num*10 + int(b[1:-1])
    

def solve(bts:list):
    q = [(0, 0)]
    seen1 = set()
    seen2 = set()

    while q:
        depth, dist = q.pop(0)

        if dist in seen2:
            continue

        if depth <= 3:
            seen1.add(dist)
        seen2.add(dist)    

        for b in bts:
            d2 = press(b, dist)
            if len(str(d2)) <= 4:
                q.append((depth+1, d2))

    print(f"Part 1: {sum(seen1)}")
    print(f"Part 2: {sum(seen2)}")

                                
if __name__ == "__main__":
    with open("input.txt", "r") as file:
        bts = file.readline().split()
    solve(bts)
