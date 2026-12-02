# worthy_task :)

# if it's not a deep copy, it's always a shallow copy
a = 5
b = a
a = 7

print(a)
print(b)

a = [1, 2]
b = a
a.append(3) # would be OK with a = [3, 4], but this is a new object actually
b.append(4)

print(a)
print(b)

tpl = ([1, 2], [3, 4])
tpl[0].append(5)
print(tpl)

a = [1, 2, 3, 4, 5]
b = [item for item in a]
a.append(6)
print(b)

a = [[1], 2, 3, 4, 5]
b = [item for item in a]
a[0].append(10)
print(b)