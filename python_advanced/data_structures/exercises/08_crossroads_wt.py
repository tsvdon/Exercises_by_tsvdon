# worthy_task :)

from collections import deque

# input
init_green_light_duration = int(input())
free_window_duration = int(input())

# logic
total_cars_passed = 0
queue = deque()
end = False

while True:
    command = input()
    if command == "END":
        print('Everyone is safe.')
        print(f"{total_cars_passed} total cars passed the crossroads.")
        break
    if command != "green":
        queue.append(command)
    else:
        green_light_duration = init_green_light_duration
        while green_light_duration:
            if queue:
                current_car = queue.popleft()
                current_car_len = len(current_car)
                if current_car_len == green_light_duration:
                    total_cars_passed += 1
                    break
                elif current_car_len < green_light_duration:
                    total_cars_passed += 1
                    green_light_duration -= current_car_len
                else:
                    seconds_to_leave = current_car_len - green_light_duration
                    if seconds_to_leave > free_window_duration:
                        print("A crash happened!")
                        print(f"{current_car} was hit at {current_car[-(seconds_to_leave - free_window_duration)]}.")
                        end = True
                        break
                    else:
                        total_cars_passed += 1
                        break
            else:
                break
    if end:
        break