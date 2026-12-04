# worthy_task :)

from collections import deque

# input
cups = deque(map(int, input().split())) # Queue
bottles = list(map(int, input().split())) # Stack

# logic
wasted_liters = 0

while cups:
    current_cup = cups.popleft()
    while bottles:
        current_bottle = bottles.pop()
        if current_bottle >= current_cup:
            wasted_liters += current_bottle - current_cup
            break
        else:
            current_cup -= current_bottle
    if not bottles:
        print("Cups:", *cups)
        break
else:
    bottles.reverse()
    print("Bottles:", *bottles)

print(f"Wasted litters of water: {wasted_liters}")