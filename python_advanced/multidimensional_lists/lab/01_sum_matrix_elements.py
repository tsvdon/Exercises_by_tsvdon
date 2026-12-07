# input
rows, cols = map(int, input().split(", "))

# logic
matrix = []
matrix_sum = 0

for _ in range(rows):
    row = list(map(int, input().split(", ")))
    matrix_sum += sum(row)
    matrix.append(row)

# output
print(matrix_sum)
print(matrix)