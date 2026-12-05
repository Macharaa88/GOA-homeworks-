# 2)
languages = ("Python", "C++", "JavaScript", "Go", "Rust", "C#")

print("პირველი:", languages[0])
print("მესამე:", languages[2])
print("ბოლო:", languages[-1])
print("სიგრძე:", len(languages))


# 3)
numbers = (14, 3, 28, 9, 42, 17)

print("ყველაზე პატარა:", min(numbers))
print("ყველაზე დიდი:", max(numbers))
print("ჯამი:", sum(numbers))


# 4)
words = ("Python", "HTML", "Python", "CSS", "Python")
target = "Python"

print("რაოდენობა:", words.count(target))
print("პირველი ინდექსი:", words.index(target))


# 5)
names = ("გიორგი", "ნინო", "ლუკა", "მარიამი", "საბა")

first, second, *rest = names

print("პირველი:", first)
print("მეორე:", second)

for name in rest:
    print(name)


# 6)
# https://www.codewars.com/kata/5390bac347d09b7da40006f6/train/python

def to_jaden_case(string):
    string = string.split(" ")
    result = []
    for i in string:
        result.append(i.capitalize())
    return " ".join(result)


# 7)
# https://www.codewars.com/kata/55b42574ff091733d900002f/train/python

def friend(x):
    result  = []
    for i in x:
        if len(i) == 4:
            result.append(i)
    return result


# 8)
# https://www.codewars.com/kata/5264d2b162488dc400000001/train/python

def spin_words(sentence):
    sentence = sentence.split(" ")
    result = []
    for i in sentence:
        if len(i) >= 5:
            result.append(i[::-1])
        else:
            result.append(i)
    return " ".join(result)