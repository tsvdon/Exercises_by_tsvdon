# input
text = input()

# logic
sorted_chars_list = sorted(set(text))

#print(type(sorted_chars_list))
#print(*sorted_chars_list, sep="\n")

for char in sorted_chars_list:
    print(char + ": " + str(text.count(char)) + " time/s")