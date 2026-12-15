from functools import reduce

def operate(operator: str, *args: int) -> int | float:
    def add():
        return reduce(lambda x, y: x + y, args)
    def subtract():
        return reduce(lambda x, y: x - y, args)
    def multiply():
        return reduce(lambda x, y: x * y, args)
    def divide():
        return reduce(lambda x, y: x / y, args)
    match operator:
        case "+":
            return add()
        case "-":
            return subtract()
        case "*":
            return multiply()
        case "/":
            return divide()

print(operate("+", 1, 2, 3))

print(operate("*", 3, 4))