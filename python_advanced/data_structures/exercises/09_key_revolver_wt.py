# worthy_task :)

from collections import deque

# functions
def reload():
    for _ in range(gun_barrel_size):
        if bullets:
            barrel_bullets.append(bullets.popleft())

# input
bullet_price = int(input())
gun_barrel_size = int(input())
bullets = deque(reversed(list(map(int, input().split()))))
locks = deque(map(int, input().split()))
intelligence_value = int(input())

# logic
used_bullets = 0
barrel_bullets = deque()
reload()

while locks:
    if barrel_bullets:
        current_bullet = barrel_bullets.popleft()
        used_bullets += 1
        current_lock = locks.popleft()
        if current_lock >= current_bullet:
            print("Bang!")
        else:
            print("Ping!")
            locks.appendleft(current_lock)
    if not barrel_bullets:
        if bullets:
            print("Reloading!")
            reload()
        else:
            if locks:
                print(f"Couldn't get through. Locks left: {len(locks)}")
                break
else:
    print(f"{len(barrel_bullets) + len(bullets)} bullets left. Earned ${intelligence_value - used_bullets * bullet_price}")