# for asc order

def bubble_sort(array):
    is_sorted = False
    i = 0
    while not is_sorted:
        is_sorted = True
        for j in range(len(array) - i):
            if array[j - 1] > array[j]:
                array[j - 1], array[j] = array[j], array[j - 1]
                is_sorted = False
        i += 1
    return array

def run():
    array = [int(x) for x in input().split()]
    result = bubble_sort(array)
    print(*result, sep=' ')

run()