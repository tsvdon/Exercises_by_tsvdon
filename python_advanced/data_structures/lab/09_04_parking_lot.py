# input
count = int(input())

# logic
cars_set = set()

for _ in range(count):
    command = input()
    direction, number = command.split(", ")
    if direction == "IN":
        cars_set.add(number)
    elif direction == "OUT":
        cars_set.remove(number)

# output
if cars_set:
    for car in cars_set:
        print(car)
else:
    print("Parking Lot is Empty")