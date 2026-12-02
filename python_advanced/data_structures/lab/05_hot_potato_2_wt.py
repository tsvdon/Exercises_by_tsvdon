# worthy_task :)

# solution with lists
# input
names_list = input().split()
potato_toss = int(input())

# logic and output
while len(names_list) > 1:
    current_toss = potato_toss
    while current_toss > len(names_list):
        current_toss -= len(names_list)
    else:
        print(f"Removed {names_list.pop(current_toss - 1)}")
        names_list = names_list[current_toss - 1:] + names_list[:current_toss - 1]
else:
    print(f"Last is {names_list.pop()}")