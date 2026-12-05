#1)
for i in range(10):
    print("David")

#2)
start = int(input("Enter start: "))
end = int(input("Enter end: "))
step = int(input("Enter step: "))

for i in range(start, end, step):
    print(i)

#3)
n = int(input("Enter number: "))
n2 = 0

for i in range(0, n + 1, 2):
    n2+=i

print(n2)