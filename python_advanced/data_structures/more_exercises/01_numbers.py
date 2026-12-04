# input
set_1 = set(map(int, input().split()))
set_2 = set(map(int, input().split()))
n = int(input())

# logic
for _ in range(n):
    command = input()
    if command.startswith("Add"):
        action, set_num, *numbers = command.split()
        if set_num == "First":
            set_1.update(map(int, numbers))
        elif set_num == "Second":
            set_2.update(map(int, numbers))
    elif command.startswith("Remove"):
        action, set_num, *numbers = command.split()
        if set_num == "First":
            set_1.difference_update(map(int, numbers))
        elif set_num == "Second":
            set_2.difference_update(map(int, numbers))
    elif command == "Check Subset":
        print(set_1.issubset(set_2) or set_1.issuperset(set_2))

list_1 = sorted(set_1)
list_2 = sorted(set_2)

# output
print(*list_1, sep=", ")
print(*list_2, sep=", ")