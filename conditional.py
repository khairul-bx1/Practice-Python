



num1 = int(input("enter the value : "))
op = input("enter the operator : ")
num2 = int(input("enter the value : "))


if ( op == '+') :
    print( num1 + num2)
elif ( op == '-') :
    print( num1 - num2)
elif ( op == '*') :
    print(num1 * num2)
elif ( op == '/') :
    print( num1 / num2)
elif ( op == '%') :
    print( num1 % num2 )
else :
    print("invalid operator")