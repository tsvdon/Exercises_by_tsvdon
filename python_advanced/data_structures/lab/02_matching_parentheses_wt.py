# worthy_task :)

# input
text = input()

# logic and output
stack = []
for i in range(len(text)):
    char = text[i]
    if char == "(":
        stack.append(i)
    elif char == ")":
        expression = text[stack.pop():i + 1]
        print(expression)