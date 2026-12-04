# worthy_task :)

from collections import deque
from datetime import datetime, timedelta

# 1. Parse robots and their processing times (e.g., "ROB-15;SS2-10;NX800-3")
robots_input = input().split(";")
robots = []
for item in robots_input:
  name, proc_time = item.split("-")
  robots.append({
      "name": name,
      "process_time": int(proc_time),
      "free_at": None,  # Tracks when the robot becomes available
  })

# 2. Parse the starting time (e.g., "8:00:00")
start_time_str = input()
current_time = datetime.strptime(start_time_str, "%H:%M:%S")

# Initialize all robots as free at the starting time
for robot in robots:
  robot["free_at"] = current_time

# 3. Read incoming products until "End"
products = deque()
while True:
  product = input()
  if product == "End":
    break
  products.append(product)

# 4. Run the assembly line simulation
while products:
  # Each second, time advances by 1 and a product reaches the robots
  current_time += timedelta(seconds=1)
  current_product = products.popleft()

  assigned = False
  for robot in robots:
    # Check robots in order of appearance
    if current_time >= robot["free_at"]:
      robot["free_at"] = current_time + timedelta(seconds=robot["process_time"])
      print(
          f"{robot['name']} - {current_product} [{current_time.strftime('%H:%M:%S')}]"
      )
      assigned = True
      break

  # If no robot is free, send the product back to the end of the line
  if not assigned:
    products.append(current_product)