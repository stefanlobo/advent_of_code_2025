import sys
from copy import deepcopy
import pprint

# Increase the recursion limit
sys.setrecursionlimit(10000)

with open("input6.txt", "r") as f:
    lines = f.readlines()

# Part 1
# final = []
# for line in lines:
#     int_list = line.split()
#     final.append(int_list)


# total = 0
# ROW, COL = len(final), len(final[0])
# for col in range(COL):
#     curr_count = 0 if final[ROW - 1][col] == "+" else 1 
#     for row in range(0, ROW - 1):
#         if final[ROW - 1][col] == "+":
#             curr_count += int(final[row][col])
#         else:
#             curr_count *= int(final[row][col])
#     print("Col:", col, "Count:", curr_count)
#     total += curr_count

# print("Total:", total)

# Part 2
final_2 = []
for line in lines:
    int_list = list(line.strip('\n'))
    final_2.append(int_list)

total = 0
running_count = 0
all_values = []
ROW, COL = len(final_2), len(final_2[0])
for col in range(COL):
    val_char = "" # new string for new column
    new_num_flag = True if final_2[ROW - 1][col] == "+" or final_2[ROW - 1][col] == "*" else False
    if new_num_flag:
        if final_2[ROW - 1][col] == "*":
            operation = "*"
        elif final_2[ROW - 1][col] == "+":
            operation = "+"
        running_count = 0 if operation == "+" else 1

    for row in range(0, ROW - 1):
        if final_2[row][col].isdigit():
            val_char += final_2[row][col]
    
    #print("Pre running count:", running_count)
    if val_char.isdigit():
        val_int = int(val_char)
        if operation == "*":
            running_count *= val_int
        else:
            running_count += val_int
    else:
        all_values.append(running_count)
    #print("Post running count:", running_count)


    print("Col:", val_int, "Operation:", operation ,"Count:", running_count, "Total:", total)

all_values.append(running_count)
for val in all_values:
    total += val

print(all_values)
print("Total:", total)