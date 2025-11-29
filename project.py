

# userName = input("enter your username : ").lower()
# password = input("enter your password : ").lower()
# fruits = ['banana', 'mango']
# if userName == 'beex' and password == 'admin':
#     entry = input("enter the shop ? yes / no : ").lower()
#     if entry == 'yes':
#         while True:
#             n = input("Fruit you want (or type 'exit' to stop): ").lower()
#             if n == 'exit':
#                 print("Thank you for shopping!")
#                 break
#             if n in fruits:
#                 print(f"{n} bought successfully")
#             else:
#                 print("Item not available at this time")
#     elif entry == 'no':
#         print("Thank you, visit again!")
# else:
#     print("Invalid Admin Password")







# phone =  {
#     'samsung' : {'model' : 's24 Ultra', 'price' : 124000},
#     'apple' : {'model' : '13 pro max', 'price' : 120000},
#     'redmi' : {'model' : 'Note 11s', 'price' : 30000}
# }

# entry = input("Do you want to enter the Shop? Yes / No : ").lower()

# if entry == 'yes':
#     username = input("Enter your name : ")
#     password = input("Enter your password : ")

#     if username == 'beex' and password == 'admin':
#         while True:
#             n = input("Do you want to buy a phone? yes / no : ").lower()
            
#             if n == 'yes':
#                 phoneName = input("Enter your phone brand (Samsung/Apple/Redmi): ").lower()

#                 if phoneName in phone:
#                     print("\nPhone Details:")
#                     for key, value in phone[phoneName].items():
#                         print(f"{key} : {value}")
#                     print()
#                 else:
#                     print("Phone not found!\n")

#             else:
#                 print("Thank you for visiting!")
#                 break
#     else:
#         print("Username or password incorrect. Please try again.")

       




# account = {
#     'name' : '',
#     'age' : 0,
#     'number' : '',
#     'balance' : 0
# }

# creat = input("creat account ? yes/no : ").lower()
# if creat == 'yes':
#     account['name'] = input("enter your name : ")
#     account['age'] = int(input("enter your age : "))
#     account['number'] = int(input("enter your number : "))
#     account['balance'] = int(input("enter deposit amount : "))
#     print("Account Creat Succesfully")
#     print('-' * 40)
#     while True:
#         print('1. Show Account\n2. Deposite\n3. Withdraw\n4. Check Balance\n5. Exit')
#         n = int(input("choice option : "))
#         print('-' * 40)
#         if n == 1:
#             print(f"Name : {account['name']}\nAge : {account['age']}\nNumber : {account['number']}\nBalance : {account['balance']}")
#             print('-' * 40)
#         elif n == 2:
#             dep = int(input("enter amount : "))
#             account['balance'] += dep
#             print("Balance Added Succesfull")
#             print('-' * 40)
#         elif n == 3:
#             wd = int(input("Withdraw amount : "))
#             if account['balance'] < 0 or account['balance'] < wd:
#                 print("insufficient Balance")
#                 print('-' * 40)
#             else:
#                 account['balance'] -= wd
#                 print("withdraw Succesfull")
#                 print('-' * 40)
#         elif n == 4:
#             print("Your balance is : ", account['balance'])
#             print('-' * 40)
#         elif n == 5:
#             break
#         else:
#             print("invalid choice")
#             print('-' * 40)
# else:
#     print("Thank you")  






product = []

def add_product :
    


























