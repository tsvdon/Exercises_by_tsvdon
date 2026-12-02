# input
n = int(input())

# logic
odd_set = set()
even_set = set()

for i in range(1, n + 1):
    name = input()
    letters_sum = sum([ord(x) for x in name])
    final_num = letters_sum // i
    if final_num % 2 != 0:
        odd_set.add(final_num)
    else:
        even_set.add(final_num)

odd_set_sum = sum(odd_set)
even_set_sum = sum(even_set)

if odd_set_sum == even_set_sum:
    result_set = odd_set.union(even_set)
elif odd_set_sum > even_set_sum:
    result_set = odd_set.difference(even_set)
else:
    result_set = odd_set.symmetric_difference(even_set)

# output
print(*result_set, sep=", ")