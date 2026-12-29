# for desc order

def insertion_sort(array):
    for i in range(1, len(array)):
        for j in range(i, 0, -1):
            if array[j - 1] < array[j]:
                array[j - 1], array[j] = array[j], array[j - 1]
            else:
                break
    return array

def run():
    array = [int(x) for x in input().split()]
    result = insertion_sort(array)
    print(*result, sep=' ')

run()