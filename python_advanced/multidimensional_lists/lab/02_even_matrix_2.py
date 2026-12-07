# input
rows = int(input())

# logic
matrix = [[int(x) for x in input().split(", ") if int(x) % 2 == 0] for _ in range(rows)]

# output
print(matrix)