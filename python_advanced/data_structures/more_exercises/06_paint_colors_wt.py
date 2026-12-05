# worthy_task :)

# this does not work, moved directly to AI after first failure

from collections import deque

# input
substrings_deque = deque(input().split())

# logic
main_colors = ("red", "yellow", "blue")
secondary_colors = ("orange", "purple", "green")

total_colors = []

while substrings_deque:
    current_substring = ''
    current_substring_2 = ''
    current_substring_left = ''
    current_substring_right = ''

    if len(substrings_deque) == 1:
        current_substring = substrings_deque[0]
    else:
        current_substring_left = substrings_deque[0]
        current_substring_right = substrings_deque[-1]
        current_substring = current_substring_left + current_substring_right
        current_substring_2 = current_substring_right + current_substring_left

    if current_substring in main_colors or current_substring in secondary_colors:
        total_colors.append(current_substring)
        if len(substrings_deque) == 1:
            substrings_deque.popleft()
        else:
            substrings_deque.popleft()
            substrings_deque.pop()
    elif (len(substrings_deque) > 1) and (current_substring_2 in main_colors or current_substring_2 in secondary_colors):
        total_colors.append(current_substring_2)
        if len(substrings_deque) == 1:
            substrings_deque.popleft()
        else:
            substrings_deque.popleft()
            substrings_deque.pop()
    else:
        if len(substrings_deque) == 1:
            if len(current_substring) >= 2:
                substrings_deque[0] = current_substring[:-1]
            else:
                substrings_deque.popleft()
        else:
            new_substring_left = ''
            if len(current_substring_left) >= 2:
                new_substring_left = current_substring_left[:-1]
            substrings_deque.popleft()

            new_substring_right = ''
            if len(current_substring_right) >= 2:
                new_substring_right = current_substring_right[:-1]
            substrings_deque.pop()

            new_substring = new_substring_left + " " + new_substring_right
            new_substring = new_substring.strip()
            if new_substring:
                if len(substrings_deque) % 2 == 0:
                    index = len(substrings_deque) // 2
                    for s in new_substring.split():
                        substrings_deque.insert(index, s)
                        index += 1
                else:
                    index = len(substrings_deque) // 2 - 1
                    for s in new_substring.split():
                        substrings_deque.insert(index, s)
                        index += 1
            else:
                substrings_deque.popleft()

verified_total_colors = []

for color in total_colors:
    if color == "orange":
        if "red" in total_colors and "yellow" in total_colors:
            verified_total_colors.append(color)
    elif color == "purple":
        if "red" in total_colors and "blue" in total_colors:
            verified_total_colors.append(color)
    elif color == "green":
        if "yellow" in total_colors and "blue" in total_colors:
            verified_total_colors.append(color)
    else:
        verified_total_colors.append(color)

# output
print(verified_total_colors)