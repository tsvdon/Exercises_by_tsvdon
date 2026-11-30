from collections import deque

# input, logic and output
queue = deque()

while True:
    command = input()
    if command == "End":
        print(f"{len(queue)} people remaining.")
        break
    if command == "Paid":
        while queue:
            print(queue.popleft())
    else:
        queue.append(command)