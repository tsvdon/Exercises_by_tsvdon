from collections import deque

# input, logic and output
liters = int(input())
queue = deque()

while True:
    command = input()
    if command == "Start":
        break
    queue.append(command)

while True:
    command = input()
    if command == "End":
        print(f"{liters} liters left")
        break
    if command.startswith("refill"):
        new_liters = int(command.split()[1])
        liters += new_liters
    else:
        needed_liters = int(command)
        if liters >= needed_liters:
            print(f"{queue.popleft()} got water")
            liters -= needed_liters
        else:
            print(f"{queue.popleft()} must wait")