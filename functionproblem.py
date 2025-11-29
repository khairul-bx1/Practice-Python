


# Basic level --------------------------------------------------


# def greet() :
#     print("hello world")
# greet()


# def square(num):
#     return num * num
# n = int(input("enter number : "))
# print("square is : " , square(n))


# def addition (a, b):
#     return a + b
# n1 = int(input("enter number : "))
# n2 = int(input("enter number : "))
# print('addition is : ', addition(n1, n2))


# def is_even(n) :
#     if n % 2 == 0:
#         return True
#     else :
#         return False
# print(is_even(19))


# def greet_user(name = 'guest') :
#     print("heelo", name)
# greet_user()


# def power( base, exponent = 2) :
#     return base ** exponent
# print(power(2))

# def number(*num):
#     return num
# print(sum(number(10, 30, 40)))


# def display(*args, **kwargs) :
    
#     flat_arg = []
#     for i in args :
#         if isinstance(i, (tuple, list)) :
#             flat_arg.extend(i)
#         else :
#             flat_arg.append(i)
#     arg = ", ".join(str(a) for a in flat_arg)
#     print("positional argument is : ", arg)
    
#     if kwargs:
#         str_kwargs = "\n".join(f"{k}:{v}" for k, v in kwargs.items())
#         print("keyword argument :\n", str_kwargs)
    
    
# display((10, 20, 30), [40, 50], 60, name = 'bee', age = 20)


# def max_num(a, b):
#     if a > b:
#         return a
#     else:
#         return b
# print("Max number is ", max_num(10, 20))


# def factorial(x) :
#     fac = 1
#     for i in range(1, x + 1):
#         fac *= i
#     return fac
# n = int(input("enter a number : "))
# print("Factoral is : ", factorial(n))


# def is_prime (x) :
#     if x <= 1:
#         return False
#     for i in range(2, x) :
#         if x % i == 0:
#             return False
#         return True
# print(is_prime(7))


# def reversed_string(s) :
#     temp = ''
#     for i in range(len(s) - 1, -1, -1):
#         temp += s[i]
#     return temp
# s = input("enter string : ")
# print(reversed_string(s))