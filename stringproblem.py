


# Basic string Problem ----------------------------------------

# 1. Remove all extra spaces from a string Example: " I love python " → "I love python"

# string = input("enter string with space : ").strip()
# print(string)



# 2. Reverse a string without using slicing ([::-1]) Use loop or manual logic.

# string = input("enter string : ")
# for ln in range(len(string) - 1 , -1, -1):
#     print(string[ln], end="")



# 3. Check if a string is palindrome Case-insensitive.

# s = input("enter a string : ")
# palindrome = s[::-1]
# if s == palindrome:
#     print("Palindrome")
# else:
#     print("Not palidrome")



# 4. Normalize a string to lowercase without using .lower() Convert uppercase → lowercase manually (ASCII logic).

# s = input('enter string : ')
# result = ""
# for ch in s:
#     ascii_code = ord(ch)
#     if 65 <= ascii_code <= 90:
#         lower_ch = chr(ascii_code + 32)
#         result += lower_ch
#     else :
#         result += ch
# print(result)



# 3. Count letters, digits, whitespace, special characters separately

# s = input('enter sentence : ')
# letter = 0
# digit = 0
# space = 0
# character = 0
# for ch in s:
#     if ch.isalpha() :
#         letter += 1
#     elif ch.isdigit() :
#         digit += 1
#     elif ch == " " :
#         space += 1
#     else:
#         character += 1
# print(f"Letter : {letter}\nDigit : {digit}\nspace : {space}\ncharacter : {character}")



# 4. Replace all vowels with a special symbol (*) Used in data anonymization.

# s = input("enter string : ")
# replace = ""
# vowel = 'aeiouAEIOU'
# for ch in s:
#     if ch in vowel:
#         replace += "*"
#     else :
#         replace += ch
# print(replace)



# 5. Reverse each word but keep sentence order

# s = input("enter sentence : ").split()
# for ch in s:
#     print(ch[::-1], end=" ")
     
     
     
# Intermediate problem --------------------------------------------------


# 6. Remove all non-alphanumeric characters Example: "He!!o-12#" → "Heo12"

# s = input("enter string : ")
# numeric = ""
# for ch in s:
#     if ch.isalnum():
#         numeric += ch
# print(numeric)



# Extract Number from string
    
# str = "My number 989"
# digit = ""
# for char in str:
#     if char.isdigit() :
#         digit += char
# print(digit)



#remove duplicate whil epreseving the order

# s = input("enter string : ")
# result = ""
# st = set()
# for char in s:
#     if char not in st:
#         result += char
#         st.add(char)
# print(result)



# most frequent character 

# s = input("enter string : ")
# freq = {}
# for char in s:
#     if char in freq:
#         freq[char] += 1
#     else :
#         freq[char] = 1
# print(freq)