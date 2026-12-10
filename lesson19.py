# 1)
movies1 = {"Titanic", "Avatar", "Fast and Furious", "Harry Potter", "Joker"}
movies2 = {"Titanic", "Avatar", "Batman", "Spider-Man", "Joker"}

movies1.add("The Matrix")

movies1.remove("Titanic")
movies2.add("Titanic")

print(movies1)
print(movies2)
print(movies1.intersection(movies2))


# 2)
languages1 = {"Python", "Java", "C++", "JavaScript", "C#"}
languages2 = {"Python", "Ruby", "C++", "PHP", "Swift"}

print(languages1.intersection(languages2))


# 3)
languages1 = {"Python", "Java", "C++", "JavaScript", "C#"}
languages2 = {"Python", "Ruby", "C++", "PHP", "Swift"}

print(languages1.intersection(languages2))


# 4)
students = set()

while True:
    print("1 - Add student")
    print("2 - Remove student")
    print("3 - Show students")
    print("4 - Check student")
    print("5 - Exit")

    choice = input("Choose: ")

    if choice == "1":
        name = input("Enter name: ")
        students.add(name)

    elif choice == "2":
        name = input("Enter name: ")
        students.discard(name)

    elif choice == "3":
        print(students)

    elif choice == "4":
        name = input("Enter name: ")
        print(name in students)

    elif choice == "5":
        break


# 5)
set1 = {1, 2, 3, 4, 5, 6, 7}
set2 = {5, 6, 7, 8, 9, 10}

print("Union:", set1.union(set2))

print("Only set1:", set1.difference(set2))

print("Only set2:", set2.difference(set1))

print("Common:", set1.intersection(set2))

print(set1.issubset(set2))


# 6)
# https://www.codewars.com/kata/5259b20d6021e9e14c0010d4/train/python

def reverse_words(text):
    words = text.split(" ")
    reversed_words = []
    for i in words:
        reversed_words.append(i[::-1])
    return " ". join (reversed_words)

# 7) 
# https://www.codewars.com/kata/544aed4c4a30184e960010f4/train/python

def divisors(integer):
    n_list = []
    for i in range(2,integer):
        if integer % i == 0:
            n_list.append(i)
    if n_list == []:
        return str(integer) + " is prime"
    return n_list

# 8) 
# https://www.codewars.com/kata/563cf89eb4747c5fb100001b/train/python

def remove_smallest(numbers):
    if not numbers:
        return []
    result = numbers.copy()
    result.remove(min(numbers))
    return result

# 9)
#  https://www.codewars.com/kata/5266876b8f4bf2da9b000362/train/python

def likes(names):
    count = len(names)

    if count == 0:
        return "no one likes this"
    elif count == 1:
        return names[0] + " likes this"
    elif count == 2:
        return names[0] + " and " + names[1] + " like this"
    elif count == 3:
        return names[0] + ", " + names[1] + " and " + names[2] + " like this"
    else:
        return names[0] + ", " + names[1] + " and " + str(count - 2) + " others like this"
    
# 10)
#  https://www.codewars.com/kata/523f5d21c841566fde000009/train/python

def array_diff(a, b):
    result = []
    for item in a:
        if item not in b:
            result.append(item)
    return result