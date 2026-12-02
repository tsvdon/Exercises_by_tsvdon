# worthy_task :)

from collections import deque

# input
queue = deque(input().split())
potato_toss = int(input())

# logic and output
while len(queue) > 1:
    queue.rotate(-(potato_toss - 1))
    print(f"Removed {queue.popleft()}")
else:
    print(f"Last is {queue.popleft()}")