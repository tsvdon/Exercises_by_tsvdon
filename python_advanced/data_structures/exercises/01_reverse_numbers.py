# input and logic
stack = list(map(int, input().split()))

# output
while stack:
    print(stack.pop(), end=" ")