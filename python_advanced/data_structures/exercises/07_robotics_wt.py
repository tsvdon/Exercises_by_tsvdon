# worthy_task :)

from collections import deque

# functions
def convert_clock_time_to_seconds(clock_time_: str) -> int:
    total_seconds_ = 0
    hours_, minutes_, seconds_ = clock_time_.split(':')
    total_seconds_ += int(hours_) * 3600 + int(minutes_) * 60 + int(seconds_)
    return total_seconds_

def convert_seconds_to_clock_time(total_seconds_: int) -> str:
    hours_ = total_seconds_ // 3600
    total_seconds_ -= hours_ * 3600
    minutes_ = total_seconds_ // 60
    total_seconds_ -= minutes_ * 60
    seconds_ = total_seconds_
    if hours_ >= 24:
        days_ = hours_ // 24
        hours_ -= days_ * 24
    return f"{str(hours_).zfill(2)}:{str(minutes_).zfill(2)}:{str(seconds_).zfill(2)}"

# input
robots = [x for x in input().split(";")]

clock_time = input()
seconds = convert_clock_time_to_seconds(clock_time)

robots_dict = {}
for robot in robots:
    name, time = robot.split("-")
    time = int(time)
    robots_dict[name] = [time, seconds + 1]

#print(robots_dict)

products_queue = deque()
while True:
    product = input()
    if product == 'End':
        break
    products_queue.append(product)

# logic
while products_queue:
    seconds += 1
    #print(seconds)
    right_robot = None
    for robot in robots_dict:
        if robots_dict[robot][1] == seconds:
            curr_product = products_queue.popleft()
            print(f"{robot} - {curr_product} [{convert_seconds_to_clock_time(seconds)}]")
            robots_dict[robot][1] += robots_dict[robot][0]
            right_robot = robot
            break
    if right_robot is not None:
        for robot in robots_dict:
            if robots_dict[robot][1] == seconds and robot != right_robot:
                robots_dict[robot][1] += 1
    else:
        products_queue.rotate(-1)
    #print(robots_dict)