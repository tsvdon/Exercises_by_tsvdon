# for asc order

def binary_search(left_idx, right_idx, array, target):
    if left_idx > right_idx:
        return -1
    mid_idx = (left_idx + right_idx) // 2
    if array[mid_idx] == target:
        return mid_idx
    if array[mid_idx] > target:
        right_idx = mid_idx - 1
    else:
        left_idx = mid_idx + 1
    return binary_search(left_idx, right_idx, array, target)
    
def run():
    array = [int(x) for x in input().split()]
    #array.reverse()
    target = int(input())
    left_idx = 0
    right_idx = len(array) - 1
    result = binary_search(left_idx, right_idx, array, target)
    print(result)

run()