# worthy_task :)

# input
rows, cols = map(int, input().split(", "))

# logic and output
matrix = [list(map(int, input().split())) for _ in range(rows)]

for col in range(cols):
    col_sum = 0
    for row in range(rows):
        col_sum += matrix[row][col]
    print(col_sum)