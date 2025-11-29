



# def showdata():
#     print("heeloo beex")
# showdata()

# def sum (a, b):
#     print(a + b)
# sum(20, 30)

# def sum (a,b = 2):
#     print(a + b)
# sum(30)

# def square (x) :
#     return x * x
# print(square(10))


# def function_name():
#     print("Welcome")
#     message = input("enter your name : ")
#     print("Hey", message)
# function_name()



# def simple_interest(p, n, r) :
#     print("Principle Amount : ", p)
#     print("Number of years : ", n)
#     print("rate of interest : ", r)
#     si = (p*n*r) / 100
#     print("Simple interest is : ", si)
# simple_interest(10000, 3, 12.25)
# print("-" * 50)





# def addition(a, b):
#     print("Welcome")
#     print("addition is : ", a + b)
# for i in range(1):
#     a = int(input("enter first number : "))
#     b = int(input("enter second number : "))
#     addition(a, b)


# def display(name):
#     age = 22
#     print(f"{name} is {age} years old")
#     print(locals())
# display("beex")

# country = "Bangladesh" # Global variable
# def display() :
#     name = 'beex' # Local Variable
#     print(name)
#     print(country)
# display()
# print("outside", country)
# print(globals())




# num = 10 # Global variable
# def display() :
#     global num
#     num = num + 5 # local variable
#     num = 20
#     print("Inside : ", num)
# display()
# print("Outside : ", num) 


# return---------------------------------------------------


# def simple_interest(p,n,r) :
#     si = (p*n*r) / 100
#     print("Simple interest is : ", si)
#     return si
#     print("HEllo cracker")
# P = 1000
# N = 9
# R = 9.25
# var = simple_interest(P, N, R)
# print(var)
# total = P + var
# print("Total payable amount : ", total)


# def display() :
#     return [10, 10.2, 'crakcer']
# print(display())
# print(type(display()))


# def cal(a, b) :
#     if a > 0:
#         return
#     add = a + b
#     sub = a - b
#     return add, sub
# print(cal(-10, 30))
# print(f"Add is : {n1}\nSub is : {n2}")



# Function is an object ----------------------------------

# def display() :
#     print("Hellllo")
# print(type(display))

# creating aliases for function ------------------

# def display() :
#     print('heelo')
# var = display
# var() # aliases


# nested function ----------------------------

# def outer () :
#     print("heeey")
#     def inner() :
#         print("byee")
#     inner()
# outer()



# Positional Arguments --------------------------

# def display(name, age) :
#     print(f"name is : {name} and age is {age}")
# display('bee', 20)

# keyword arguments -------------------------------

# def display(name, age):
#      print(f"name is : {name} and age is {age}")
# display(name = "bee", age = 20)

# mixing positional and keyword arguments ------------------------

# def display(name, age) :
#     print(f"name is {name} and age is {age}")
# display('bee', age = 30)



# Deafault argument ------------------------------------------

# def total_cost( items = {}, currency = 'bdt'):
    # total = sum(items.values())
    # print("Total cost is : ", total, currency)
    # print(items)
    # print(currency)
# cart = {'apple' : 1.00, 'banana' : 0.75, 'orange' : 2}
# total_cost("usd")

# mixing variable length keyword positional argument -------------------------

# def addition(*nums) :
#     sum1 = 0
#     for i in nums :
#         sum1 += i
#     return sum1
# print(addition(10, 20, 30)) 
# print(addition( 20, 30)) 
# print(addition(20, 10, 20, 30)) 


# def addition(**nums) :
#     return sum(nums.values())
# print(addition(n1 = 10, n2 = 20, n3 = 30)) 
# print(addition(n1 = 10, n2 = 20)) 
# print(addition(n1 = 10, n2 = 20, n3 = 30, n4 = 40)) 


# def display( *num, **nums) :
#     print(type(num))
#     print(sum(nums.values()))
#     return sum(num)
# print(display(100, 200, 300, n1 = 10, n2 = 20, n3 = 30))



# Mixing multiple type of arguments
# positional, keyword, default, variable lenght positional arg, variable lenght keyword arg


# def info(age, name = 'N/A'):
#     print(name)
#     print(age)
# info( name= 'bee', age=30) # kyeword ---> positional

# def info (*city, age, name) :
#     print(f"name is : {name}\nage is : {age}\ncity is : {", ".join(city)}")
# info('bd', 'dhaka', name ='bee', age=20,)

# def display(city, *marks, name = "N/A", age = 0) :
#     if isinstance (city, (tuple, list)) :
#         str_city = ", ".join(city)
#     else:
#         str_city = city
        
#     print("Marks : ", ", ".join(map(str, marks)))
#     print(f"name is : {name}\nage is : {age}\ncity is : {str_city}")
# display(('bd', 'dhaka'), 10, 20, 30, name='bee', age=20)



# Lambda Function -----------------------------------------


# def addition(x, y):
#     return x + y
# print(addition(2, 4))
# add = lambda x, y = 1 : x + y
# print(add(x = 1000))

# num = lambda x, y: (x + y, x - y)
# addition , subtraction = (20, 30)
# print("addition is : ", addition)
# print("Subtraction is : ", subtraction)


# Using lambda with the sorted() function :

# data =['bee', 'ceee', 'dee', 'feee', 'geee']
# print(sorted(data, key=len))



# def converter ( usd_val ):
#     bdt = usd_val * 120
#     print(f"{usd_val} USD = {bdt} BDT")
# n = int(input("enter value : "))
# converter(n)


# Nested Lambda Function -------------------------

# def outer() :
#     return  lambda num1 , num2 : num1 + num2
# add = outer()
# print(add(1, 3)) 


# Python lambda function with if-else -------------------

# num1 = 20
# num2 = 30
# max1 = lambda n1, n2 : n1 if n1 >= n2 else n2
# print(max1(num1, num2))

# nums = [2, 3, 5, 6]
# squares = lambda data:[i * i for i in nums]
# print(squares(nums))


# IIFE function ------------------------------------------- for one time exicution

# result = (lambda a, b : a + b)(3,4)
# print(result)


# First class function -----------------------

# def display(msg):
#     def xyz():
#         pass
#     return xyz
    
# def demo(func):
#     pass
# demo(display)



# def get_name():
#     name = input("enter your name : ")
#     last_name = input("enter your last name : ")
#     return name + " " + last_name
# def display(func):
#     print(func)
# display(get_name())




