# worthy_task :)

from collections import deque

# input
materials_stack = list(map(int, input().split()))
magic_queue = deque(map(int, input().split()))

# logic
presents_dict = {
    150: "Doll",
    250: "Wooden train",
    300: "Teddy bear",
    400: "Bicycle"
}
final_presents_dict = {}

while materials_stack and magic_queue:
    current_material = materials_stack[-1]
    current_magic = magic_queue[0]
    current_total_magic = current_material * current_magic

    if current_total_magic in presents_dict.keys():
        current_present = presents_dict[current_total_magic]
        if current_present not in final_presents_dict.keys():
            final_presents_dict[current_present] = 0
        final_presents_dict[current_present] += 1
        materials_stack.pop()
        magic_queue.popleft()
    elif current_material == 0 and current_magic == 0:
        materials_stack.pop()
        magic_queue.popleft()
        continue
    elif current_material == 0:
        materials_stack.pop()
        continue
    elif current_magic == 0:
        magic_queue.popleft()
        continue
    elif current_total_magic < 0:
        materials_stack.append(materials_stack.pop() + magic_queue.popleft())
    elif current_total_magic > 0:
        materials_stack[-1] += 15
        magic_queue.popleft()

if "Doll" in final_presents_dict.keys() and "Wooden train" in final_presents_dict.keys() or \
    "Teddy bear" in final_presents_dict.keys() and "Bicycle" in final_presents_dict.keys():
    print("The presents are crafted! Merry Christmas!")
else:
    print("No presents this Christmas!")
if materials_stack:
    print("Materials left:", ", ".join(map(str, reversed(materials_stack))))
if magic_queue:
    print("Magic left:", ", ".join(map(str, magic_queue)))

if final_presents_dict:
    sorted_final_presents_dict = dict(sorted(final_presents_dict.items()))
    for present, count in sorted_final_presents_dict.items():
        print(f"{present}: {count}")