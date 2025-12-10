import sys
from copy import deepcopy
import pprint

# Increase the recursion limit
sys.setrecursionlimit(10000)

grounds = []
with open("input4.txt", "r") as f:
    lines = f.readlines()

for line in lines:
    char_list = []
    # print(line)
    for row in line.strip():
        char_list.append(row)

    grounds.append(char_list)

pprint.pprint(grounds)

directions = [(-1, 0), (1, 0), (0, -1), (0, 1), (-1, -1), (-1, 1), (1, -1), (1, 1)]

# def dfw(grounds, x, y):
#     count = 0
#     for direciton in directions:
#         dx = direciton[0]
#         dy = direciton[1]

#         nx = x + dx
#         ny = y + dy

#         if 0 <= nx < len(grounds) and 0 <= ny < len(grounds[0]):
#             if grounds[nx][ny] == "@" or grounds[nx][ny] == "x":
#                 count += 1
#             elif grounds[nx][ny] == ".":
#                 continue

#     if count < 4:
#         grounds[x][y] = "x"
#         return 1
#     else:
#         return 0

# count = 0
# for row in range(len(grounds)):
#     for col in range(len(grounds[row])):
#         if grounds[row][col] == ".":
#             continue

#         count += dfw(grounds, row, col)
#         print("Row:", row, "Col:", col, "Count:", count)

# pprint.pprint(grounds)
# print(count)


# Part 2
def dfw(grounds, x, y):
    count = 0
    for direciton in directions:
        dx = direciton[0]
        dy = direciton[1]

        nx = x + dx
        ny = y + dy

        if 0 <= nx < len(grounds) and 0 <= ny < len(grounds[0]):
            if grounds[nx][ny] == "@" or grounds[nx][ny] == "x":
                count += 1
            elif grounds[nx][ny] == ".":
                continue

    if count < 4:
        grounds[x][y] = "x"
        return 1
    else:
        return 0


prev_count = -1
count = 0

cache = []
while prev_count != count:
    prev_count = count
    for row in range(len(grounds)):
        for col in range(len(grounds[row])):
            if grounds[row][col] == ".":
                continue
            temp = count

            count += dfw(grounds, row, col)
            if count > temp:
                cache.append((row, col))

            print("Row:", row, "Col:", col, "Count:", count)
    for mark in cache:
        x = mark[0]
        y = mark[1]
        grounds[x][y] = "."
    cache = []

pprint.pprint(grounds)
print(count)
