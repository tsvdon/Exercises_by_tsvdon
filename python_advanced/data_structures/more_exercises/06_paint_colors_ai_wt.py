# worthy_task :)

from collections import deque

substrings = deque(input().split())

main_colors = {"red", "yellow", "blue"}
secondary_colors = {
    "orange": {"red", "yellow"},
    "purple": {"red", "blue"},
    "green": {"yellow", "blue"},
}

found_colors = []

while substrings:
    first = substrings.popleft()
    last = substrings.pop() if substrings else ""

    combination_1 = first + last
    combination_2 = last + first

    if combination_1 in main_colors or combination_1 in secondary_colors:
        found_colors.append(combination_1)
    elif combination_2 in main_colors or combination_2 in secondary_colors:
        found_colors.append(combination_2)
    else:
        first = first[:-1]
        last = last[:-1]

        middle_index = len(substrings) // 2

        if last:
            substrings.insert(middle_index, last)
        if first:
            substrings.insert(middle_index, first)

# Filter out secondary colors that don't have both required main colors formed
final_colors = []
for color in found_colors:
    if color in main_colors:
        final_colors.append(color)
    elif secondary_colors[color].issubset(found_colors):
        final_colors.append(color)

print(final_colors)