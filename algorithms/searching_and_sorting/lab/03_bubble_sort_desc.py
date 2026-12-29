# for desc order

def bubble_sort(array):
    for i in range(len(array) - 1):
        for j in range(1, len(array) - i):
            if array[j - 1] < array[j]:
                array[j - 1], array[j] = array[j], array[j - 1]
    return array

def run():
    array = [int(x) for x in input().split()]
    result = bubble_sort(array)
    print(*result, sep=' ')

run()