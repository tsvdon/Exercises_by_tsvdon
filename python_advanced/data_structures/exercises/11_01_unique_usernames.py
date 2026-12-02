# input
n = int(input())

# logic
unames_set = set()

for _ in range(n):
    unames_set.add(input())

# output
print(*unames_set, sep="\n")