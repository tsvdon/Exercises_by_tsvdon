def linear_search(array, target):
    for idx, val in enumerate(array):
        if val == target:
            return idx
    return -1


def run():
    array = [int(x) for x in input().split()]
    target = int(input())
    result = linear_search(array, target)
    print(result)

    
run()


