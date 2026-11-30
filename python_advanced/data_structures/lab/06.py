# just for the tuple
# input
floats_tuple = tuple([float(x) for x in input().split()])

# logic
floats_dict = {}

for num in floats_tuple:
    if num not in floats_dict:
        floats_dict[num] = 0
    floats_dict[num] += 1

# output
for num, count in floats_dict.items():
    print(f"{num} - {count} times")