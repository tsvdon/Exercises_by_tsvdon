# worthy_task :)

from collections import deque

# Read the two sequences
chocolates = [int(x) for x in input().split(", ")]
milk_cups = deque(int(x) for x in input().split(", "))

milkshakes = 0

while chocolates and milk_cups and milkshakes < 5:
    current_choc = chocolates[-1]
    current_milk = milk_cups[0]

    # Check if both are <= 0 before mixing
    if current_choc <= 0 and current_milk <= 0:
        chocolates.pop()
        milk_cups.popleft()
        continue

    # Check if only chocolate is <= 0
    if current_choc <= 0:
        chocolates.pop()
        continue

    # Check if only milk is <= 0
    if current_milk <= 0:
        milk_cups.popleft()
        continue

    # Try to make a milkshake
    if current_choc == current_milk:
        milkshakes += 1
        chocolates.pop()
        milk_cups.popleft()
    else:
        milk_cups.append(milk_cups.popleft())
        chocolates[-1] -= 5

# Print final results
if milkshakes == 5:
    print("Great! You made all the chocolate milkshakes needed!")
else:
    print("Not enough milkshakes.")

if chocolates:
    print(f"Chocolate: {', '.join(map(str, chocolates))}")
else:
    print("Chocolate: empty")

if milk_cups:
    print(f"Milk: {', '.join(map(str, milk_cups))}")
else:
    print("Milk: empty")