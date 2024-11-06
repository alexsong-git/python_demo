a = 5
b = a

print(id(a))
print(id(b))

a = a + 2
print(id(a))
print(id(b))
print(id(7))

list1 = [1, 2, 3]
list2 = list1
list1[0] = 10

