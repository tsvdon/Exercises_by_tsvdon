# input
count = int(input())

# logic
names_set = set()

for _ in range(count):
    names_set.add(input())

# output
for name in names_set:
    print(name)