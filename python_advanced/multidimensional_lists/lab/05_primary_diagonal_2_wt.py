# worthy_task :)

# input
n = int(input())

# logic
matrix = [[int(x) for x in input().split()] for _ in range(n)]
diagonal_sum = 0

for i in range(n):
    diagonal_sum += matrix[i][i]

# output
print(diagonal_sum)