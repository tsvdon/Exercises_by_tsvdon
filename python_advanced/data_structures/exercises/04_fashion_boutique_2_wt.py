# worthy_task :)

# copied solution and perhaps the best
# input
stack = list(map(int, input().split()))
rack_capacity = int(input())

# logic
racks_count = 0
used_rack_capacity = 0

while stack:
    current_item = stack.pop()
    # After taking out a new item, do I now need to take out a new rack?
    if racks_count == 0 or used_rack_capacity == rack_capacity or used_rack_capacity + current_item > rack_capacity:
        racks_count += 1
        used_rack_capacity = 0
    used_rack_capacity += current_item

# output
print(racks_count)