# for asc order

def binary_search(array, target):
    left_idx = 0
    right_idx = len(array) - 1
    while left_idx <= right_idx:
        mid_idx = (left_idx + right_idx) // 2
        elem = array[mid_idx]
        if elem == target:
            return mid_idx
        if elem > target:
            right_idx = mid_idx - 1
        else:
            left_idx = mid_idx + 1
    return -1

def run():
    array = [int(x) for x in input().split()]
    #array.reverse()
    target = int(input())
    result = binary_search(array, target)
    print(result)

run()