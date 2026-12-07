# worthy_task :)

# input
rows, cols = map(int, input().split(", "))

# logic
#cols_sums_list = [0 for _ in range(cols)]
cols_sums_list = [0] * 6

for _ in range(rows):
    cols_list = input().split()
    for i in range(cols):
        cols_sums_list[i] += int(cols_list[i])

# output
print(*cols_sums_list, sep="\n")