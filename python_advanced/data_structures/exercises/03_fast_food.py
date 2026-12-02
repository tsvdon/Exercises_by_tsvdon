from collections import deque

# input
food_quantity = int(input())
queue = deque(map(int, input().split()))

# logic and output
print(max(queue))

while queue:
    current_order = queue.popleft()
    if current_order <= food_quantity:
        food_quantity -= current_order
    else:
        print("Orders left:", current_order, *queue)
        break
else:
    print("Orders complete")