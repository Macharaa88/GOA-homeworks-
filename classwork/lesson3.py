#1)
name="David"
i=0
while i < 20:
    print(name)
    i += 1

#2)
i=0
while i <= 100:
    print (i)
    i += 2

#3)
correct_password= "python123"
password = input("Enter password: ")
while password != correct_password:
    password = input("Try again")
print("Access Granted!")