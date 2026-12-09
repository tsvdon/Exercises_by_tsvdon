# input
matrix = [[int(char) for char in string.strip().split()] for string in input().split("|")]

# logic
matrix.reverse()
flattened_matrix = [cell for row in matrix for cell in row]

# output
print(*flattened_matrix)