# worthy_task :)

from collections import deque

# functions
def add_to_honey(bee: int, operator_: str, nectar: int) -> None:
    global total_honey
    if operator_ == "+":
        total_honey += abs(bee + nectar)
    elif operator_ == "-":
        total_honey += abs(bee - nectar)
    elif operator_ == "*":
        total_honey += abs(bee * nectar)
    elif operator_ == "/":
        total_honey += abs(bee / nectar)

# input
bees_queue = deque(map(int, input().split()))
nectar_stack = list(map(int, input().split()))
operators_queue = deque(input().split())

# logic
total_honey = 0

while bees_queue and nectar_stack:
    current_bee = bees_queue[0]
    current_nectar = nectar_stack[-1]

    if current_nectar >= current_bee:
        operator = operators_queue[0]
        if operator == "/" and current_nectar == 0:
            bees_queue.popleft()
            operators_queue.popleft()
            nectar_stack.pop()
            continue
        else:
            add_to_honey(bees_queue.popleft(), operators_queue.popleft(), nectar_stack.pop())
    else:
        nectar_stack.pop()
        continue

# output
print(f"Total honey made: {total_honey}")
if bees_queue:
    print("Bees left:", ", ".join(map(str, bees_queue)))
if nectar_stack:
    print("Nectar left:", ", ".join(map(str, nectar_stack)))