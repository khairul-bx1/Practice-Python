

# num = int(input('enter a number : '))

# if ( num > 0 ) : 
#     print('positive')
# elif ( num < 0 ) :
#     print('negative')
# else :
#     print('zero')


# num = int(input("enter your number : "))

# if ( num % 2 == 0) :
#     print("even")
# else :
#     print('odd')


# num1 = int(input("enter number one : "))
# num2 = int (input("enter number two : "))

# if ( num1 > num2) :
#     print(num1, "is large")
# elif ( num1 < num2) :
#     print( num2, "is large")
# else : 
#     print("equal")


# num = int(input('enter number : '))
# sum = 0
# i = 1

# while ( i <= num) :
#     sum += i
#     i += 1
#     print(sum)


# num = int(input("enter number : ")) 

# for i in range ( 1, 10 + 1) :
#     print(i, "*", num , "=", i * num)



# num = int(input("enter your number : "))
# count = 0
# temp = abs(num)

# if temp == 0 :
#     count = 1
# else : 
#     while temp > 0:
#         temp //= 10
#         count += 1
# print("count number is : ", count)


# num = int(input("enter number :  "))
# rev = 0
# temp = abs(num)

# while temp > 0:
#     digit = temp % 10
#     reversed_num = rev * 10 + digit
#     rev = reversed_num
#     temp //= 10
# print(rev)


# num  = int(input("enter a number : "))
# fac = 1
# for i in range (1, num + 1) :
#     fac *= i
# print("Factorial is : ", fac)


# num = int(input("enter a number : "))
# even = 0
# odd = 0
# i = 1

# while i <= num :
#     if i % 2 == 0 :
#         even += i
#     else :
#         odd += i
#     i += 1
# print("Even is : ", even)
# print("Odd is : ", odd)


# num  = int(input("How many number do you input : : "))
# maximum = None
# i = 1

# while i <= num:
#     number = float(input("enter your number : "))
#     if maximum is None or number > maximum :
#         maximum = number
#     i += 1
    
# print("Maximum number is : ", maximum)



# num = int(input("enter number : "))
# temp = num
# sum_of_power = 0
# digits = 0
# n = num

# while ( n > 0) :
#     digits += 1
#     n //= 10

# while temp > 0 :
#     digit = temp % 10
#     sum_of_power += digit ** digits
#     temp //= 10

# if ( sum_of_power == num) :
#     print(num, "is armstrong")
# else :
#     print(num, "is not armstrong")
        
        
        
        
           
# Day 3 ----------------------------------------------------------------


# age = int(input("enter your age : ")) 
# if ( age >= 18) :
#     print("Vote") 
# else :
#     print("No")


# my_string = input("input : ")
# character = len(my_string)
# spaces = my_string.count(" ")
# digit = sum(dig.isdigit() for dig in my_string)
# print(f"Character count : {character} , Spaces Count : {spaces}, Digit count : {digit}")


# n = int(input("enter number : "))
# sum = 0
# for i in range(1, n+1) :
#     sum += i
# print(sum)


# string = input("enter your string : ")
# vowel_count = 0
# for ch in string :
#     if ch in "aeiouAEIOU" :
#         vowel_count += 1
# print("vowel count : ", vowel_count)


# my_string = "hello beex"
# rev = ""
# for ch in my_string:
#     rev = ch + rev
# print(rev)
# for i in range(len(my_string) - 1 , -1, -1) :
#     rev += my_string[i]
# print(rev)


# character = input("enter your character : ")
# upper = 0
# lower = 0
# digit = 0
# special = 0
# for ch in character :
#     if ch.isupper() :
#         upper += 1
#     elif ch.islower() :
#         lower += 1
#     elif ch.isdigit() :
#         digit += 1
#     else :
#         special += 1
# print("Upper : ", upper)
# print("Lower : ", lower)
# print("Digit : ", digit)
# print("Special : ", special)


# n = int(input('enter your number : '))
# max_num = None
# for num in range(n) :
#     number = float(input("enter number : "))
#     if max_num is None or number > max_num :
#         max_num = number
# print("largest is : ", max_num)


# string = input("enter a string : ").lower()
# rev = string[::-1]
# if ( string == rev) :
#     print("Yes it is palindrome")
# else :
#     print("Not palindrome")


# n = int(input("enter a value : "))
# for i in range (1, n+1) :
#     for k in range (0, n-i):
#         print(" ", end="")
#     for j in range (1, i+1) :
#         print("* ", end="")
#     print()



# string = input("enter your string : ").lower()
# d = {}
# for x in string :
#     if x not in d:
#         d[x] = 1
#     else :
#         d[x] += 1
# print(d)













