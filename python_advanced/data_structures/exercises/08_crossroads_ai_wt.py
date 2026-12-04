# worthy_task :)

from collections import deque

green_light_duration = int(input())
free_window_duration = int(input())

cars_queue = deque()
total_cars_passed = 0

while True:
    command = input()
    if command == "END":
        print("Everyone is safe.")
        print(f"{total_cars_passed} total cars passed the crossroads.")
        break

    if command == "green":
        current_green = green_light_duration

        while cars_queue and current_green > 0:
            car = cars_queue.popleft()
            car_length = len(car)

            if car_length <= current_green:
                # Car passes completely during the green light
                current_green -= car_length
                total_cars_passed += 1
            else:
                # Car enters on green, needs the free window to finish
                remaining_chars = car_length - current_green
                current_green = 0

                if remaining_chars <= free_window_duration:
                    total_cars_passed += 1
                else:
                    # Crash occurs in the free window
                    hit_index = car_length - remaining_chars + free_window_duration
                    print("A crash happened!")
                    print(f"{car} was hit at {car[hit_index]}.")
                    exit()
    else:
        cars_queue.append(command)