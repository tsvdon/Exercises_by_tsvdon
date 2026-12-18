def recursive_array_sum(array, idx):
    if idx == len(array) - 1:
        return array[idx]
    return array[idx] + recursive_array_sum(array, idx + 1)


def run():
    array = [int(x) for x in input().split()]
    idx = 0
    print(recursive_array_sum(array, idx))


run()