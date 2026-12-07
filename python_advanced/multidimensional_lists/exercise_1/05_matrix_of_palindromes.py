# input
rows, cols = map(int, input().split())

# logic and output
for i in range(rows):
    enclosing_letter = chr(ord("a") + i)
    for j in range(cols):
        middle_letter = chr(ord("a") + i + j)
        print(enclosing_letter + middle_letter + enclosing_letter, end=" ")
    print()