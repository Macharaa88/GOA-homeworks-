#1
numbers = []
for i in range (10):
    number = int(input("შეიყვანეთ რიცხვი: "))
    numbers.append(number)
n = set(numbers)
print(n)

#2
# add is magaliti
numbers = {1, 2, 3}
numbers.add(4)
print(numbers)

names = {"Gio", "Nika"}
names.add("David")
print(names)

# remove is magaliti
numbers = {1, 2, 3}
numbers.remove(2)
print(numbers)

names = {"Gio", "Nika", "David"}
names.remove("Gio")
print(names)

# union is magaliti
a = {1, 2, 3}
b = {3, 4, 5}
print(a.union(b))

x = {"Gio", "Nika"}
y = {"David", "Gio"}
print(x.union(y))

# intersection is magaliti
a = {1, 2, 3}
b = {2, 3, 4}
print(a.intersection(b))

x = {5, 6, 7}
y = {6, 7, 8}
print(x.intersection(y))

# difference is magaliti
a = {1, 2, 3}
b = {2, 3, 4}
print(a.difference(b))

x = {5, 6, 7}
y = {6, 8}
print(x.difference(y))

# symmetric_difference is magaliti
a = {1, 2, 3}
b = {2, 3, 4}
print(a.symmetric_difference(b))

x = {5, 6, 7}
y = {6, 7, 8}
print(x.symmetric_difference(y))