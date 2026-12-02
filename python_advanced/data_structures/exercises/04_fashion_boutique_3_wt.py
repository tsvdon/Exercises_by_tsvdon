# worthy_task :)

# similar logic to 1st solution
# input
stack = list(map(int, input().split()))
init_rack_capacity = int(input())

# logic
racks_count = 1
rack_capacity = init_rack_capacity

while True:
    if stack:
        current_item = stack.pop()
    else:
        if rack_capacity == init_rack_capacity:
            racks_count -= 1
        break
    if rack_capacity > current_item:
        rack_capacity -= current_item
    elif rack_capacity == current_item:
        racks_count += 1
        rack_capacity = init_rack_capacity
    else:
        stack.append(current_item)
        racks_count += 1
        rack_capacity = init_rack_capacity

# output
print(racks_count)