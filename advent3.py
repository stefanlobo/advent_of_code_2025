import functools

input_txt = "input3.txt"
with open(input_txt, "r") as f:
    lines = f.readlines()

lines = [line.rstrip() for line in lines]
final = 0

# Part 1
# for line in lines:
#     print(line)
#     l = -1
#     l_pos = 0
#     r = -1
#     for pos in range(len(line) - 1):
#         char = line[pos]
#         val = int(char)
#         if val > l:
#             l = val
#             l_pos = pos

#     for post in range(l_pos + 1, len(line)):
#         char = line[post]
#         val = int(char)
#         if val > r:
#             r = val

#     # Initial Way
#     # ans = [l,r]
#     # ans = "".join([str(x) for x in ans])
#     # ans = int(ans)

#     # Better Way
#     ans = l * 10 + r
#     final += ans
#     print("L", l, "R", r, "Ans:", ans)

# print(final)

# Part 2

import functools

@functools.cache
def func(val, digits):

    # Check if there's any digit to process
    if digits == 0:
        return 0

    # Check if we have to take all of the remaining digits
    if len(val) == digits:
        return int(val)

    # Take this digit
    # For the 12th digit, we need 10 ^ (12 - 1)
    a = (int(val[0]) * 10 ** (digits - 1)) + func(val[1:],
         digits-1)

    # Discard this digit
    b = func(val[1:], digits)

    # Return the greater value
    return max(a, b)

sum = 0
for line in lines:
    sum += func(line, 12)

print(sum)