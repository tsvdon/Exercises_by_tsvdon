# worthy_task :)

from collections import deque

bullet_price = int(input())
barrel_size = int(input())
bullets = [int(b) for b in input().split()]  # Stack (pop from end)
locks = deque([int(l) for l in input().split()])  # Queue (popleft from front)
intelligence_value = int(input())

bullets_fired = 0
current_barrel = barrel_size

while bullets and locks:
  current_bullet = bullets.pop()
  current_lock = locks[0]

  bullets_fired += 1
  current_barrel -= 1

  if current_bullet <= current_lock:
    print("Bang!")
    locks.popleft()
  else:
    print("Ping!")

  if current_barrel == 0 and bullets:
    print("Reloading!")
    current_barrel = barrel_size

if not locks:
  money_earned = intelligence_value - (bullets_fired * bullet_price)
  print(f"{len(bullets)} bullets left. Earned ${money_earned}")
else:
  print(f"Couldn't get through. Locks left: {len(locks)}")