# input
rows, cols = map(int, input().split())
matrix = [input().split() for _ in range(rows)]

# logic
command = input()
next_command = False

while command != "END":
    elems = command.split()
    if len(elems) != 5 or elems[0] != "swap":
        print("Invalid input!")
        command = input()
        continue
    for i in range(1, 5):
        elem = elems[i]
        if not elem.isdecimal():
            next_command = True
            break
        elem = int(elem)
        if i % 2 != 0 and not 0 <= elem <= rows - 1:
            next_command = True
            break
        if i % 2 == 0 and not 0 <= elem <= cols - 1:
            next_command = True
            break
    if next_command:
        print("Invalid input!")
        next_command = False
        command = input()
        continue
    matrix[int(elems[1])][int(elems[2])], matrix[int(elems[3])][int(elems[4])] = matrix[int(elems[3])][int(elems[4])], matrix[int(elems[1])][int(elems[2])]
    for r in range(rows):
        print(*matrix[r][0:cols])
    command = input()