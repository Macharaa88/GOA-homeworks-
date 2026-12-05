# 1)
sentence = "Birds fly across blue skies"
list = sentence.split()
for i in list:
    print(i)


# 2)
sentence = "Python,JavaScript,HTML,CSS"
list = sentence.split(",")
print(len(list))
for i in list:
    print(i)


# 3)
#https://www.codewars.com/kata/5412509bd436bd33920011bc/train/python

def maskify(cc):
    if len(cc) > 4:
        masked = "#" * (len(cc) - 4) + cc[-4:]
    else:
        masked = cc
    return masked


# 4)
#https://www.codewars.com/kata/558fc85d8fd1938afb000014/train/python

#1
def sum_two_smallest_numbers(numbers):
    smallest_1 = numbers[0]
    for i in numbers:
        if i < smallest_1:
            smallest_1 = i
    numbers.remove(smallest_1)
    smallest_2 = numbers[0]
    for i2 in numbers:
        if i2 < smallest_2:
            smallest_2 = i2
    return smallest_2 + smallest_1

#2
def sum_two_smallest_numbers(numbers):
    n = sorted(numbers)
    return n[0] + n[1]

# 5)
#https://www.codewars.com/kata/51f2d1cafc9c0f745c00037d/train/python

def solution(text, ending):
    if ending == "":
        return True
    return text[-len(ending):] == ending