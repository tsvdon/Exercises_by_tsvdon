def recursive_factorial(number):
    if number == 0:
        return 1
    return number * recursive_factorial(number - 1)


def run():
    number = int(input())
    print(recursive_factorial(number))


run()