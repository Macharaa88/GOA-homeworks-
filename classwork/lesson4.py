#1)
age=int(input("Enter your age: "))

if age >= 0 and age < 12:
    print("You are a child")
elif age >= 12 and age < 18:
    print("You are a teenager")
elif age >= 18 and age < 60:
    print("you are an adult")
elif age >= 60 and age < 100:
    print("you are old")
else:
    print("Bad age")


#2)
score = int(input("Enter your score: "))

if score > 90 and score < 100:
    print("A")
elif score > 80 and score < 90:
    print("B")
elif score > 70 and score < 80:
    print("C")
elif score > 50 and score < 70:
    print("E")
elif score > 0 and score < 50:
    print("F")
else:
    print("Wrong Score! Try again!")