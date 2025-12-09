from re import findall

input_txt = "input2.txt"
with open(input_txt, "r") as f:
    numbers_list = f.readline().split(",")

final = 0
# Part 1
"""
for x in numbers_list:
    start, end = x.split("-")
    for i in range(int(start), int(end) + 1):
        i_string = str(i)
        if len(i_string) % 2 == 0:
            first_half = i_string[: len(i_string) // 2]
            second_half = i_string[len(i_string) // 2 :]
            if first_half == second_half:
                final += i
print(final)
"""

b = 0
# Part 2
for x in numbers_list:
    start, end = x.split("-")
    for i in range(int(start), int(end) + 1):
        if findall(r'^(\d+)\1+$', str(i)): b += i

print(b)