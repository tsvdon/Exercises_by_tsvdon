# for asc order

def insertion_sort(array):
    for i in range(1, len(array)):
        j = i
        while j > 0 and array[j] < array[j - 1]:
            array[j], array[j - 1] = array[j - 1], array[j]
            j -= 1
    return array

def run():
    array = [int(x) for x in input().split()]
    result = insertion_sort(array)
    print(*result, sep=' ')

run()