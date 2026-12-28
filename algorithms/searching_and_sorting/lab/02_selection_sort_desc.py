# for desc order

def selection_sort(array):
    for i in range(len(array) - 1):
        max_idx = i
        for j in range(i + 1, len(array)):
            if array[j] > array[max_idx]:
                max_idx = j
        array[i], array[max_idx] = array[max_idx], array[i]
    return array

def run():
    array = [int(x) for x in input().split()]
    result = selection_sort(array)
    print(*result, sep=' ')

run()