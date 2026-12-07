# worthy_task :)

# note in the video current_sum >= largest_sum instead of >
# >= would be for the last largest sum

# input
rows, cols = map(int, input().split(", "))

# logic
matrix = []
largest_sum = None
largest_sum_coordinates = ()

for i in range(rows):
    row = list(map(int, input().split(", ")))
    matrix.append(row)
    for j in range(cols):
        if i >= 1 and j >= 1:
            current_sum = matrix[i - 1][j - 1] + matrix[i - 1][j] + matrix[i][j - 1] + matrix[i][j]
            if largest_sum is None or current_sum > largest_sum:
                largest_sum = current_sum
                largest_sum_coordinates = (i, j)

row = largest_sum_coordinates[0]
col = largest_sum_coordinates[1]

# output
print(f"{matrix[row - 1][col - 1]} {matrix[row - 1][col]}")
print(f"{matrix[row][col - 1]} {matrix[row][col]}")
print(largest_sum)