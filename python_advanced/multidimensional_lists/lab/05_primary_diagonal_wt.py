# worthy_task :)

# input
n = int(input())

# logic
diagonal_sum = 0
i = 0

for i in range(n):
    row_list = input().split()
    for j in range(n):
        if j == i:
            diagonal_sum += int(row_list[j])

# output
print(diagonal_sum)