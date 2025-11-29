

# name = "hello beex"
# # print(name)
# # print(len(name))
# # print(name[::-1])

# for i in range(len(name)) :
#     print(i ,name[i])
    
# for x in range(len(name)-1, -1, -1) :
#     print(name[x], x)



# name = 'BeeX12'
# l = name.lower()
# print(l)
# u = name.upper()
# print(u)
# c = name.capitalize()
# print(c)
# t = name.title()
# print(t)

# print(name.find('B', 1))
# print(name.index('e', 6))
# print(name.isalpha())
# print(name.isdigit())
# print(name.isalnum())


# a = 65
# print(chr(a))
# b = 'A' 
# print(ord(b))



# txt1 = "welcome to {fname}".format(fname = 'beex')
# print(txt1)
# txt2 = "welcome to {0} {1}".format("beex", "b")
# print(txt2)
# txt3 = "welcome to {} {}".format('beex', "B")
# print(txt3)



# String Method ----------------------------------------------------

# my_string = "Hello beex"
# char = my_string[1]
# char = my_string[1:5]
# print(char)


# name = "Yoooo"
# sentence = my_string + " " + name
# print(sentence)
# if "oo" in name :
#     print("yes")
# else :
#     print("No")
# for i in name :
#     print(i)


# my_string = "   Hello World   "
# my_string = my_string.strip()
# print(my_string)

# my_string = "hello beex"
# my_list = my_string.split()
# new_string = " ".join(my_list)
# print(my_string.startswith("helli"))
# print(my_string.upper())
# print(my_string.endswith('e'))
# print(my_string.count('a'))
# print(my_string.replace('beex', 'Beex'))
# print(my_list)
# print(new_string)

# var = "beex"
# my_string = "the variable is %s " % var
# print(my_string)
# num = 3
# my_number = "the variable is %d" % num
# print(my_number)
# float_number = 3.1416
# my_float = "the variable is %.2f" % float_number
# print(my_float)
# all_string = f"the variable is {var} and {my_number}"
# print(all_string)







# ---------------------------------------------------------------------------------------------



# Count vowels in a string.

# s = input("enter string : ")
# vowel = 'aeiouAEIOU'
# count = 0

# for i in s:
#     if i in vowel:
#         count += 1
# print(count)

# s = input("enter string : ")
# vowel = 'aeiouAEIOU'
# count = {}
# for ch in s:
#     if ch in vowel:
#         ch_low = ch.lower()
#         count[ch_low] = count.get(ch_low, 0) + 1
# print(count)



# Count uppercase, lowercase, digits, special characters.

# s = input("enter string : ")
# upper_c = 0
# lower_c = 0
# digit_c = 0
# special_c = 0

# for ch in s:
#     if ch.isupper():
#         upper_c += 1
#     elif ch.islower():
#         lower_c += 1
#     elif ch.isdigit():
#         digit_c += 1
#     else:
#         special_c += 1
# print("Upper : ", upper_c)
# print("lower : ", lower_c)
# print("digit : ", digit_c)
# print("special : ", special_c)



# Remove spaces from a string.

# s = input("enter string : ")
# re = s.replace(" ", "")
# print(re)


# Reverse a string without using [::-1].

# s = input("enter string : ")
# rev = ""
# for ch in range(len(s) - 1, -1, -1):
#     rev += s[ch]
# print(rev)


# Find the frequency of each character (Counter banned).

# s = input("enter string : ")
# freq = {}
# for ch in s:
#     ch_low = ch.lower()
#     freq[ch_low] = freq.get(ch_low, 0) + 1
# for ch in sorted(freq):
#     print(f"{ch} : {freq[ch]}")


# Check whether two strings are anagrams.

# s1 = input("enter string : ")
# s2 = input("enter string : ")

# if sorted(s1) == sorted(s2):
#     print("They are anagram")
# else:
#     print("They are not anagram")

# s1 = input("enter string : ")
# s2 = input("enter string : ")

# def char_count(s) :
#     freq = {}
#     for ch in s:
#         freq[ch] = freq.get(ch, 0) + 1
#     return freq
# if char_count(s1) == char_count(s2):
#     print("they are anagram")
# else:
#     print("They are not anagram")


# s1 = input("enter string : ")
# s2 = input("enter string : ")

# def clean_string(s):
#     s = s.lower()
#     s = "".join(ch for ch in s if ch.isalnum())
#     return s
# def char_count(s) :
#     freq = {}
#     for ch in s:
#         freq[ch] = freq.get(ch, 0) + 1
#     return freq

# if char_count(clean_string(s1)) == char_count(clean_string(s2)) :
#     print("this is angram")
# else:
#     print("Not angram")


# Find the first non-repeating character.

# s = input("enter string : ")
# freq = {}
# for ch in s:
#     freq[ch] = freq.get(ch, 0) + 1
# found = False
# for ch in s:
#     if freq[ch] == 1:
#         print("First non repeating character is : ", ch)
#         found = True
#         break
# if not found:
#     print("No non-repeating character found.")


# Check if a string contains only digits (without isdigit()).

# s = input('enter character : ')

# if len(s) == 0:
#     print("empty string")
# else :
#     is_digit = True
#     for ch in s:
#         if ch < '0' or ch > '9': 
#             is_digit = False
#             break
#     if is_digit:
#         print("This string contain digit only")
#     else:
#         print("This character contain no digit")


# Convert a sentence into title case manually (no .title())


# s = input("enter string : ")
# word = s.split()
# little_case_word = []
# for ch in word:
#     new_word = ch[0].upper() + ch[1:].lower()
#     little_case_word.append(new_word)
# titile_case_sentence = " ".join(little_case_word)
# print(titile_case_sentence)


# Remove all duplicate characters but keep order.


# s = input("enter string : ")
# result = ""
# order = set()
# for ch in s:
#     if ch not in order:
#         result += ch
#         order.add(ch)
# print(result)


# Replace multiple spaces → single space


# s = input("enter string : ")
# space = ""
# prev_space = False
# for ch in s :
#     if ch == " ":
#         if not prev_space:
#             space += " "
#             prev_space = True
#     else:
#         space += ch
#         prev_space = False
# print(space)


# Count how many words are in the string (no split()).

# s = input("ente string : ")
# word_count = 0
# in_word = False
# for ch in s:
#     if ch.isalnum():
#         if not in_word:
#             word_count += 1
#             in_word = True
#     else:
#         in_word = False
# print("Word : ", word_count)


# String-numbers sum 

# s = input("enter string : ")
# words = ""
# str_sum = 0
# for ch in s:
#     if ch.isdigit():
#         words += ch
#     else:
#         if words != "":
#             str_sum += int(words)
#             words = ""
# if words != "":
#     str_sum += int(words)
# print("sum is :", str_sum)

