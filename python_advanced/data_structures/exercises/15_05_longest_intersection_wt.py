# worthy_task :)

# input
n = int(input())

# logic
set_1 = set()
set_2 = set()
max_len = 0
max_list = []

for _ in range(n):
    nums_1, nums_2 = input().split("-")
    start_num_1, end_num_1 = map(int, nums_1.split(","))
    for i in range(start_num_1, end_num_1 + 1):
        set_1.add(i)
    start_num_2, end_num_2 = map(int, nums_2.split(","))
    for i in range(start_num_2, end_num_2 + 1):
        set_2.add(i)
    set_3 = set_1.intersection(set_2)
    set_1.clear()
    set_2.clear()
    set_3_len = len(set_3)
    if set_3_len > max_len:
        max_len = set_3_len
        max_list = sorted(set_3)

# output
print(f"Longest intersection is {max_list} with length {max_len}")