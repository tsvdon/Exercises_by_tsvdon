# worthy_task :)

def recursive_power(number: int, power: int) -> int:
    result = 1
    if power == 0:
        return result
    result = number * recursive_power(number, power - 1)
    return result

print(recursive_power(2, 5))

# print(recursive_power(10, 100))