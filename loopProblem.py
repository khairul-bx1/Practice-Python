

# Basic problem with loop ------------------------------------------------------

# 1. Print numbers from 1 to N . Using both for and while.

# n = int(input("enter your number : "))
# for number in range(1, n+1) :
#     print(number)



# 2. Print even numbers from 1 to N

# n = int(input("enter your number : "))
# for number in range(1, n+1) :
#     if ( number % 2 == 0) :
#         print(number)



# 3. Print the sum of numbers from 1 to N

# n = int(input("enter your number : "))
# sum = 0
# for number in range(1, n+1 ) :
#     sum += number
# print("Sum of number is : ", sum) 



# 4. Count how many digits are in a number (Using while loop)

# n = int(input("enter your number : "))
# dig = 0
# while n :
#     n //= 10
#     dig += 1
# print("total digit : ", dig)



# 5. Find the product of digits in a number (While + modulo)

# n = int(input("enter your number : "))
# product = 1
# while n > 0 :
#     digit = n % 10
#     product *= digit
#     n //= 10
# print("product : ", product)



# 6. Reverse a number using while (no string)

# n = int(input("enter number :  "))
# rev = 0
# while n > 0 :
#     lastDig = n % 10
#     rev = rev * 10  + lastDig
#     n //= 10
# print(rev)



# 7. Print multiplication table of any number 1×N table.

# n = int(input("enter your number : "))
# for i in range(1, 11) :
#     print(i, "X", n, "=", i * n)



# Intermediate problem --------------------------------------------------


# 8. Count how many even and odd digits a number has

# n = int(input("enter your number : "))
# even_count = []
# odd_count = []
# temp = n
# while temp > 0 :
#     digit = temp % 10
#     if (digit % 2 == 0) :
#         even_count.append(digit)
#     else :
#         odd_count.append(digit)
#     temp //= 10
# even_count.reverse()
# odd_count.reverse()

# print("Even digits:", even_count, "Count:", len(even_count))
# print("Odd digits:", odd_count, "Count:", len(odd_count))



# 9. Print all factors of a number using loop

# n = int(input("enter number : "))
# for i in range(1, n + 1) :
#     if ( n % i == 0 ) :
#         print(i , end= " ")



# 10. Check if a number is prime using loop (up to √n but using loop logic) 

# n = int(input('enter your number : '))
# if n <= 1:
#     print("This is not prime number ")
# else :
#     is_prime = True
#     for i in range(2, int(n ** 0.5) + 1) :
#         if n % i == 0:
#             is_prime = False
#             break
#     if is_prime:
#         print("This is prime Number")
#     else :
#         print("THis is not prime number")



# 11. Print Fibonacci series (first N terms) Loop + swap technique.

# n = int(input("How many terms  : "))
# a , b = 0, 1
# count = 0
# while count < n:
#     print(a, end=" ")
#     a, b = b, a + b
#     count += 1
# for _ in range(n) :
#     print(a, end=" ")
#     a, b = b, a + b



# 12 Find maximum number from N user inputs Using loop, no built-in max().

# n = int(input("how many number input : "))
# max_number = 0
# for i in range(n) :
#     number = float(input(f"enter number {i+1} : "))
#     if number > max_number:
#         max_number = number
# print("Max number is : ", max_number)



# Calculate factorial of N using a loop

# n = int(input("enter number : "))
# fac = 1
# for  i in range(1, n+1) :
#     fac *= i
# print("Factorial is : ", fac)



# Advance Problem -----------------------------------------------


# 14. Print all prime numbers in a given range (start to end) Nested loops logic.

# start = int(input("enter start number : "))
# end = int(input("enter end number : "))
# print(f"prime number between {start} and end {end}")
# for num in range(start, end + 1) :
#     if num <= 1:
#         continue
#     is_prime = True
#     for prime in range(2, int(num ** 0.5) + 1) :
#         if num % prime == 0:
#             is_prime = False
#             break
#     if is_prime:
#             print(num, end=" ")



# 15. Print pattern (star pyramid)

# num = int(input("enter the of rows :  "))
# for i in range(1, num + 1) :
#     for j in range(1, i + 1):
#         print("*", end=" ")
#     print()


# 16. Print inverted number pyramid

# num = int(input("enter the rows : "))
# for row in range(num, 0, -1) :
#     for col in range(1, row + 1):
#         print(col, end=" ")
#     print()



# 16. Generate first N Armstrong numbers using loops Nested digit calculation loops.

# n = int(input("Enter number: "))
# count = 0
# num = 0
# print(f"First {n} Armstrong numbers are:")
# while count < n:
#     temp = num
#     sum_of_digits = 0
#     digits = len(str(num)) 
#     while temp > 0:
#         digit = temp % 10
#         sum_of_digits += digit ** digits
#         temp //= 10
#     if sum_of_digits == num:
#         print(num, end=" ")
#         count += 1
#     num += 1





# SUb problem -----------------------------------------------------


# logs = [
#     "INFO 200 GET /login 12ms",
#     "INFO 200 POST /predict 20ms",
#     "INFO 200 GET /login 11ms",
#     "INFO 200 GET /predict 15ms",
# ]

# def extract_unique_endpoint(logs):
#     endpoints = set()
#     for log in logs:
#         parts = log.split()
#         endpoint = parts[3]
#         endpoints.add(endpoint)
#     return list(endpoints)  
# print(extract_unique_endpoint(logs))





# logs = [
#     "INFO 200 GET /login 12ms",
#     "INFO 200 POST /predict 20ms",
#     "INFO 200 GET /login 11ms",
#     "INFO 200 GET /predict 15ms",
# ]

# def count_endpoints(logs):
#     endpoint_count = {}
#     for log in logs:
#         parts = log.split()
#         endpoint = parts[3]
#         if endpoint in endpoint_count:
#             endpoint_count[endpoint] += 1
#         else:
#             endpoint_count[endpoint] = 1
#     return endpoint_count
# print(count_endpoints(logs))



# logs = [
#     "INFO 200 GET /login 12ms",
#     "INFO 200 POST /predict 20ms",
#     "INFO 200 GET /login 11ms",
#     "INFO 200 GET /predict 15ms",
# ]

# def sum_response(logs):
#     endpoint_time = {}
#     for log in logs:
#         parts = log.split()
#         endpoint = parts[3]
#         time_ms = int(parts[4].replace("ms", ""))
#         if endpoint in endpoint_time:
#             endpoint_time[endpoint] += time_ms
#         else:
#             endpoint_time[endpoint] = time_ms
#     return endpoint_time
# print(sum_response(logs))         



logs = [
    "INFO 200 GET /login 12ms",
    "INFO 200 POST /predict 20ms",
    "INFO 200 GET /login 11ms",
    "INFO 200 GET /predict 15ms",
]

def avg_response_time(logs):
    stat_count = {}
    for log in logs:
        parts = log.split()
        endpoint = parts[3]
        response_time = int(parts[4].replace("ms", ""))
        if endpoint in stat_count:
            