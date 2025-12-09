class Node:
    def __init__(self, value):
        self.value = value
        self.next_node = None
        self.prev_node = None

for i in range(100):
    node = Node(i)
    node.value = i
    if i == 50:
        start = node
    if i == 0:
        head = node
        prev_node = node
    else:
        prev_node.next_node = node
        node.prev_node = prev_node
        prev_node = node
    if i == 99:
        node.next_node = head
        head.prev_node = node

pw = 0
input_txt = "input1.txt"
print("Dial:", start.value)
with open(input_txt, "r") as f:
    lines = f.readlines()

for line in lines:
    print(line.strip())
    dir = line[0]
    val = int(line[1:])

    print(f"Direction: {dir}, Value: {val}")
    if dir == "L":
        for _ in range(val):
            start = start.prev_node
            if start.value == 0:
                pw += 1
    elif dir == "R":
        for _ in range(val):
            start = start.next_node
            if start.value == 0:
                pw += 1
    print("Dial:", start.value, "\n")
    # if start.value == 0:
    #     pw += 1


print(pw)