# input
rows = int(input())

# logic
matrix = []

for _ in range(rows):
    row = [int(x) for x in input().split(", ") if int(x) % 2 == 0]
    matrix.append(row)

# output
print(matrix)