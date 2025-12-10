import sys
from copy import deepcopy
import pprint

# Increase the recursion limit
sys.setrecursionlimit(10000)

with open("input6.txt", "r") as f:
    lines = f.readlines()

final = []
for line in lines:
    int_list = line.split()
    final.append(int_list)

# Part 1
total = 0
ROW, COL = len(final), len(final[0])
for col in range(COL):
    curr_count = 0 if final[ROW - 1][col] == "+" else 1 
    for row in range(0, ROW - 1):
        if final[ROW - 1][col] == "+":
            curr_count += int(final[row][col])
        else:
            curr_count *= int(final[row][col])
    print("Col:", col, "Count:", curr_count)
    total += curr_count

print("Total:", total)
