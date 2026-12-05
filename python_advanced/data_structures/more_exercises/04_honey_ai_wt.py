# worthy_task :)

from collections import deque

bees = deque(int(x) for x in input().split())
nectar = [int(x) for x in input().split()]
symbols = deque(input().split())

total_honey = 0

while bees and nectar:
    current_bee = bees[0]
    current_nectar = nectar.pop()

    if current_nectar >= current_bee:
        bees.popleft()
        symbol = symbols.popleft()

        if symbol == "+":
            total_honey += abs(current_bee + current_nectar)
        elif symbol == "-":
            total_honey += abs(current_bee - current_nectar)
        elif symbol == "*":
            total_honey += abs(current_bee * current_nectar)
        elif symbol == "/":
            if current_nectar > 0:
                total_honey += abs(current_bee / current_nectar)

print(f"Total honey made: {total_honey}")

if bees:
    print(f"Bees left: {', '.join(map(str, bees))}")
if nectar:
    print(f"Nectar left: {', '.join(map(str, nectar))}")