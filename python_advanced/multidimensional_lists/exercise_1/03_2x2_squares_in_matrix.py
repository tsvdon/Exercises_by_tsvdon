# input
rows, cols = map(int, input().split())

# logic
matrix = []
count = 0

for i in range(rows):
    matrix.append(input().split())
    for j in range(cols):
        if i >= 1 and j >= 1:
            a = matrix[i - 1][j - 1]
            b = matrix[i - 1][j]
            c = matrix[i][j - 1]
            d = matrix[i][j]
            if a == b == c == d:
                count += 1

# output
print(count)