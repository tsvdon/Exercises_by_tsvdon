# input
n = int(input())

# logic
primary_diagonal_sum = 0
secondary_diagonal_sum = 0

for i in range(n):
    row = list(map(int, input().split()))
    for j in range(n):
        if i == j:
            primary_diagonal_sum += row[j]
        if i + j == n - 1:
            secondary_diagonal_sum += row[j]

# output
print(abs(primary_diagonal_sum - secondary_diagonal_sum))