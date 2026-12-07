# worthy_task :)

# input
rows = int(input())

# logic
matrix = [[int(x) for x in input().split(", ")] for _ in range(rows)]
#print(matrix)
flattened_matrix = [num for row in matrix for num in row]

# output
print(flattened_matrix)