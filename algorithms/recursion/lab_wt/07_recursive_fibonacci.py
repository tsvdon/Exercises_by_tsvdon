# improved with AI to use manual memoization

def recursive_fibonacci(number, memo=None):
    if memo is None:
        memo = {}
    if number in memo:
        return memo[number]
    if number <= 1:
        return 1
    memo[number] = recursive_fibonacci(number - 1, memo) + recursive_fibonacci(number - 2, memo)
    return memo[number]


def run():
    number = int(input())
    print(recursive_fibonacci(number))


run()