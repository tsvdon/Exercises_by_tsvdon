def nested_loops(idx, array):
    if idx == len(array):
        print(*array, sep=' ')
        return
    for i in range(1, len(array) + 1):
        array[idx] = i
        nested_loops(idx + 1, array)


def run():
    number = int(input())
    array = [1] * number
    nested_loops(0, array)


run()