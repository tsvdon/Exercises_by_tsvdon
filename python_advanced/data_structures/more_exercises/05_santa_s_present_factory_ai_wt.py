# worthy_task :)

from collections import deque

materials = [int(x) for x in input().split()]
magic_levels = deque(int(x) for x in input().split())

presents_table = {
    150: "Doll",
    250: "Wooden train",
    300: "Teddy bear",
    400: "Bicycle",
}

crafted_presents = {}

while materials and magic_levels:
    material = materials[-1]
    magic = magic_levels[0]

    # Rule: If either or both equal 0, remove the zero(s) and continue
    if material == 0 or magic == 0:
        if material == 0:
            materials.pop()
        if magic == 0:
            magic_levels.popleft()
        continue

    total_magic = material * magic

    if total_magic in presents_table:
        present = presents_table[total_magic]
        crafted_presents[present] = crafted_presents.get(present, 0) + 1
        materials.pop()
        magic_levels.popleft()
    elif total_magic < 0:
        # Sum them, remove both, and push the sum onto materials
        materials.pop()
        magic_levels.popleft()
        materials.append(material + magic)
    else:
        # Positive product not in table: remove magic, increase material by 15
        magic_levels.popleft()
        materials[-1] += 15

# Check win conditions
pair_one = "Doll" in crafted_presents and "Wooden train" in crafted_presents
pair_two = "Teddy bear" in crafted_presents and "Bicycle" in crafted_presents

if pair_one or pair_two:
    print("The presents are crafted! Merry Christmas!")
else:
    print("No presents this Christmas!")

if materials:
    print(f"Materials left: {', '.join(str(x) for x in reversed(materials))}")
if magic_levels:
    print(f"Magic left: {', '.join(str(x) for x in magic_levels)}")

for present, count in sorted(crafted_presents.items()):
    print(f"{present}: {count}")