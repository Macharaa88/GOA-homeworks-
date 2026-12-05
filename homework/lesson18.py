#  1) 
# https://www.codewars.com/kata/559590633066759614000063/train/python

def min_max(list):
    result = [min(list), max(list)]
    return result

#  2) 
# https://www.codewars.com/kata/5813d19765d81c592200001a/train/python

def dont_give_me_five(start,end):
    n = 0
    for i in range(start,end+1):
        if "5" not in str(i):
            n += 1
    
    return n

#  3) 
# https://www.codewars.com/kata/566fc12495810954b1000030/train/python

def nb_dig(n, d):
    d = str(d)
    count = 0
    for k in range(n+1):
        sq = str(k ** 2)
        count += sq.count(d)
    return count

#  4) 
# https://www.codewars.com/kata/545a4c5a61aa4c6916000755/train/python

def gimme(input_array):
    middle_value = sorted(input_array)[1]
    return input_array.index(middle_value)

#  5) 
# https://www.codewars.com/kata/586f6741c66d18c22800010a/train/python

def sequence_sum(begin_number, end_number, step):
    if begin_number > end_number:
        return 0
    count = 0
    for i in range(begin_number,end_number + 1,step):
        count += i
    return count

#  6) 
# https://www.codewars.com/kata/51f2b4448cadf20ed0000386/train/python

def remove_url_anchor(url):
     if "#" not in url:
        return url
     result = ""
     for i in url:
        if i != "#":
            result += i
        else:
            return result

#  7) 
# https://www.codewars.com/kata/514b92a657cdc65150000006/train/python

def solution(number):
    if number < 0:
        return 0
    count = 0
    for i in range(number):
        if i % 3 == 0 or i % 5 == 0:
            count += i
    return count

#  8) 
# https://www.codewars.com/kata/5264d2b162488dc400000001/train/python

def spin_words(sentence):
    sentence = sentence.split()
    result = []
    for i in sentence:
        if len(i) >= 5:
            result.append(i[::-1])
        else:
            result.append(i)
    return " " .join(result)