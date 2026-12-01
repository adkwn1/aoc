#!/usr/bin/python3
# edit the line above to the appropriate path if required
                                                     
def solve(counts:dict):
    sorted_list = list(dict(sorted(counts.items(), key=lambda item: item[1], reverse=True)))
    top_3 = int(sorted_list[0]) * int(sorted_list[1]) * int(sorted_list[2])
    bot_3 = int(sorted_list[-3])* int(sorted_list[-2]) * int(sorted_list[-1])

    print(f"Solution 1: {top_3}\nSolution 2: {bot_3}")

                            
if __name__ == "__main__":
    with open("input.txt", "r") as file:
        memo = {}
        for line in file:
            memo[line.strip()] = memo.get(line.strip(), 0) + 1
    
    solve(memo)
