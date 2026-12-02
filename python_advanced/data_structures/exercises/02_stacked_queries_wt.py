# worthy_task :)

# input
n = int(input())

# logic
stack = []
for _ in range(n):
    query = input()
    if query.startswith("1"):
        number = int(query.split()[1])
        stack.append(number)
    elif query == "2":
        if stack:
            stack.pop()
    elif query == "3":
        if stack:
         print(max(stack))
    elif query == "4":
        if stack:
            print(min(stack))

stack.reverse()

# output
#print(*stack, sep=", ")
print(", ".join(map(str, stack)))