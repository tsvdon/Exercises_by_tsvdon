# input
n = int(input())
matrix = [[int(x) for x in input().split()] for _ in range(n)]

# logic
primary_diagonal = []
secondary_diagonal = []

for i in range(n):
    for j in range(n):
        if i == j:
            primary_diagonal.append(matrix[i][j])
        if i + j == n - 1:
            secondary_diagonal.append(matrix[i][j])

# output
print(abs(sum(primary_diagonal) - sum(secondary_diagonal)))