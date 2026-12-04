# worthy_task :)

# this was practically copy/pasted from AI without complete understanding

from collections import deque

# input
chocolates = [int(x) for x in input().split(", ")] # stack
milks = deque([int(x) for x in input().split(", ")]) # queue

# logic
milkshakes_count = 0

while milkshakes_count < 5 and chocolates and milks:
    current_chocolate = chocolates[-1]
    current_milk = milks[0]

    if current_chocolate <= 0 and current_milk <= 0:
        chocolates.pop()
        milks.popleft()
        continue

    if current_chocolate <= 0:
        chocolates.pop()
        continue

    if current_milk <= 0:
        milks.popleft()
        continue

    if current_chocolate == current_milk:
        milkshakes_count += 1
        chocolates.pop()
        milks.popleft()
    else:
        current_chocolate = chocolates.pop()
        chocolates.append(current_chocolate - 5)
        milks.append(milks.popleft())

# output
if milkshakes_count == 5:
    print("Great! You made all the chocolate milkshakes needed!")
else:
    print("Not enough milkshakes.")

if chocolates:
    print("Chocolate:", ", ".join(map(str, chocolates)))
else:
    print("Chocolate: empty")

if milks:
    print("Milk:", ", ".join(map(str, milks)))
else:
    print("Milk: empty")