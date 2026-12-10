# 8 kyu:
# 1) https://www.codewars.com/kata/50654ddff44f800200000004/train/python

# This code does not execute properly. Try to figure out why.

def multiply(a, b):
    return a * b
print(multiply(3,4))

# 2) https://www.codewars.com/kata/55685cd7ad70877c23000102/train/python
# In this simple assignment you are given a number and have to make it negative.
# But maybe the number is already negative?

def make_negative( number ):
    if number >= 0:
        number -= number * 2
    else:
        pass
    return number

# 3) https://www.codewars.com/kata/5168bb5dfe9a00b126000018/train/python
# Complete the solution so that it reverses the string passed into it.

def solution(string):
    return string[::-1]

# 4) https://www.codewars.com/kata/5265326f5fda8eb1160004c8/train/python
# We need a function that can transform a number (integer) into a string.
# What ways of achieving this do you know

def number_to_string(num : int):
    return str(num)

# 5) https://www.codewars.com/kata/53369039d7ab3ac506000467/train/python
# Complete the method that takes a boolean value and return a "Yes"
# string for true, or a "No" string for false.

def bool_to_word(boolean):
    if boolean == True:
        boolean = "Yes"
    else:
        boolean = "No"
    return boolean

# 6) https://www.codewars.com/kata/56bc28ad5bdaeb48760009b0/train/python
# Your goal is to write a function that removes the first and last characters of a string
# You're given one parameter, the original string.
# Important: Your function should handle strings of any length ≥ 2 characters.
# For strings with exactly 2 characters, return an empty string.

def remove_char(s):
    if len(s) >= 2:
        s = s[1:-1]
    else:
        pass
    return s

# 7) https://www.codewars.com/kata/56dec885c54a926dcd001095/train/python
# Very simple, given a number, find its opposite (additive inverse).

def opposite(number):
    number -= number * 2
    return number

# 8) https://www.codewars.com/kata/57a0e5c372292dd76d000d7e/train/python
# Write a function that accepts a non-negative integer n and a string s as 
# parameters,and returns a string of s repeated exactly n times.

def repeat_str(repeat, string):
    return repeat*string

# 7 kyu:
# 9) https://www.codewars.com/kata/54ff3102c1bad923760001f3/train/python
# Return the number (count) of vowels in the given string.
# We will consider a, e, i, o, u as vowels for this Kata (but not y).
# The input string will only consist of lower case letters and/or spaces.

def get_count(sentence):
    vowels = "aeiou"
    count = 0
    for i in sentence:
        if i in vowels:
            count += 1
    return count

# 10) https://www.codewars.com/kata/52fba66badcd10859f00097e/train/python
# Trolls are attacking your comment section!
# A common way to deal with this situation is to remove all of the vowels from the trolls'
# comments, neutralizing the threat.
# Your task is to write a function that takes a string and return a new string with all vowels removed.
# For example, the string "This website is for losers LOL!" would become "Ths wbst s fr lsrs LL!".
# Note: for this kata y isn't considered a vowel.

def disemvowel(string):
    vowels = "aeiouAEIOU"
    result = ""
    for char in string:
        if char not in vowels:
            result += char
    return result