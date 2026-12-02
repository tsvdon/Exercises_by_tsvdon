# worthy_task :)

from collections import deque

# input
n = int(input())

# logic
queue = deque()
index = None

for _ in range(n):
    command = input()
    petrol, distance = map(int, command.split(' '))
    queue.append(petrol - distance)

for i in range(len(queue)):
    working_queue = queue.copy()
    working_queue.rotate(-i)
    tank = 0
    while working_queue:
        current_station = working_queue.popleft()
        if tank + current_station < 0:
            break
        else:
            tank += current_station
    else:
        index = i
        break

# output
print(index)