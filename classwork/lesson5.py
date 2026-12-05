n = int(input("Enter a number: "))
count = 0
for i in range(0,n+1,3):
    count += i
print(count)




n = int(input("Enter a number: "))
i = 2
is_prime = True

if n < 2:
    is_prime = False

while i < n:
    if n % i == 0:
        is_prime = False
    i += 1

if is_prime:
    print("მარტივია")
else:
    print("არ არის მარტივი")





a = int(input("შეიყვანე პირველი რიცხვი: "))
b = int(input("შეიყვანე მეორე რიცხვი: "))

i = 1
უსგ = 1

while i <= a and i <= b:
    if a % i == 0 and b % i == 0:
        უსგ = i
    i += 1

print("უდიდესი საერთო გამყოფია:", უსგ)





a = int(input("შეიყვანე პირველი რიცხვი: "))
b = int(input("შეიყვანე მეორე რიცხვი: "))

i = a
უსჯ = 0


while 0 == უსჯ:
    if i % a == 0 and i % b == 0:
        უსჯ = i
    i += 1



print("უმცირესი საერთო ჯერადია:", უსჯ)







n = int(input("შეიყვანე რიცხვი: "))
i=1
count=0
while i<=n:
    i+=2
    count+=1
print("კენტი რიცხვების რაოდენობაა:", count)




n = int(input("შეიყვანე რიცხვი: "))
i = 0
while n > 0:
    i = n % 10
    n = n * 10 + i
    n //= 10
print("რიცხვის რევერსიაა:", n)