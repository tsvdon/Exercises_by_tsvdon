# worthy_task :)

# functions
def is_valid_opening_bracket(closing_bracket: str, opening_bracket: str) -> bool:
    if closing_bracket == ")" and opening_bracket == "(" or \
            closing_bracket == "]" and opening_bracket == "[" or \
            closing_bracket == "}" and opening_bracket == "{":
        return True
    else:
        return False

# input
text = input()

# logic
stack = []
closing_brackets = ")]}"

for char in text:
    if char not in closing_brackets:
        stack.append(char)
    else:
        if stack and is_valid_opening_bracket(char, stack[-1]):
            stack.pop()
        else:
            print("NO")
            break
else:
    print("YES")