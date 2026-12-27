def reverse_array(idx, array):
    if idx == len(array) // 2:
        return array
    array[idx], array[len(array) - 1 - idx] = array[len(array) - 1 - idx], array[idx]
    return reverse_array(idx + 1, array)


def run():
    array = list(input().split())
    reversed_array = reverse_array(0, array)
    print(*reversed_array, sep=' ')


run()