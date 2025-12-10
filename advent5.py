import sys
from copy import deepcopy
import pprint

# Increase the recursion limit
sys.setrecursionlimit(10000)

with open("input5.txt", "r") as f:
    lines = f.read()

fresh_list, avail = lines.split("\n\n")

print(avail)

indgredients = []

for line in fresh_list.split("\n"):
    start, end = line.split("-")
    start = int(start)
    end = int(end)
    indgredients.append([start, end])
        
print("Ingredients:", indgredients)

fresh_count = 0

for line in avail.split("\n"):
    number = int(line)
    for start, end in indgredients:
        if start <= number <= end:
            fresh_count += 1
            break

print("Fresh Count:", fresh_count)

# Part 2
indgredients.sort(key=lambda x: x[0])
final_ingred = []
final_ingred.append(indgredients[0])
for start, end in indgredients:
    last_start, last_end = final_ingred[-1]
    if start <= last_end:
        if end > last_end:
            final_ingred[-1][1] = end
    else:
        final_ingred.append([start, end])

final = 0
for start, end in final_ingred:
    final += end - start + 1

print("Final:", final)