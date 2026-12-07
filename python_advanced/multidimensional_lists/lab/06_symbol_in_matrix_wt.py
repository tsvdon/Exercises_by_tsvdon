# worthy_task :)

# input
n = int(input())
matrix = [[x for x in input()] for _ in range(n)]
symbol = input()

# logic and output
for i in range(n):
    for j in range(n):
        current_symbol = matrix[i][j]
        if current_symbol == symbol:
            print((i, j))
            exit()

print(f"{symbol} does not occur in the matrix")