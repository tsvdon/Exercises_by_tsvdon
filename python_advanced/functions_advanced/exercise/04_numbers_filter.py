def even_odd_filter(**kwargs):
    for command, nums_list in kwargs.items():
        if command == 'odd':
            nums_list = list(filter(lambda x: x % 2 == 1, nums_list))
        elif command == 'even':
            nums_list = list(filter(lambda x: x % 2 == 0, nums_list))
        kwargs[command] = nums_list
    return dict(sorted(kwargs.items(), key=lambda pair: -len(pair[1])))

print(even_odd_filter(
    odd=[1, 2, 3, 4, 10, 5],
    even=[3, 4, 5, 7, 10, 2, 5, 5, 2],
))

print(even_odd_filter(
    odd=[2, 2, 30, 44, 10, 5],
))