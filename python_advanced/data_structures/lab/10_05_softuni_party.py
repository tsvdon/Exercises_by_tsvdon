# input
count = int(input())

# logic
vip_guests_set = set()
regular_guests_set = set()

for _ in range(count):
    res_num = input()
    if res_num[0].isdecimal():
        vip_guests_set.add(res_num)
    else:
        regular_guests_set.add(res_num)

while True:
    command = input()
    if command == "END":
        print(len(vip_guests_set) + len(regular_guests_set))
        sorted_list = sorted(vip_guests_set)
        for res_num in sorted_list:
            print(res_num)
        sorted_list = sorted(regular_guests_set)
        for res_num in sorted_list:
            print(res_num)
        break
    if command[0].isdecimal():
        vip_guests_set.remove(command)
    else:
        regular_guests_set.remove(command)