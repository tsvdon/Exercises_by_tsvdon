# input
n = int(input())

# logic
elems_set = set()

for _ in range(n):
    line = input().split()
    while line:
        elems_set.add(line.pop())

# print
print(*elems_set, sep="\n")