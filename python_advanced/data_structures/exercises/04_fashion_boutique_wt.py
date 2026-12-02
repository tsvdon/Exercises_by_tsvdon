# worthy_task :)

# input
stack = list(map(int, input().split()))
init_rack_capacity = int(input())

# logic
racks_count = 0
rack_capacity = init_rack_capacity

while stack:
    current_item = stack.pop()
    # After taking out a new item, is their still place on the current rack?
    if rack_capacity > current_item:
        rack_capacity -= current_item
    elif rack_capacity == current_item:
        racks_count += 1
        rack_capacity = init_rack_capacity
    else:
        racks_count += 1
        rack_capacity = init_rack_capacity
        stack.append(current_item)
else:
    if rack_capacity < init_rack_capacity:
        racks_count += 1

# output
print(racks_count)