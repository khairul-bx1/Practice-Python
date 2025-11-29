


li = []
while True:
    c = int(input('''
              1. Push elements
              2. Pop elements
              3. Peek elements
              4. Display Stack
              5. Exit
              '''))
    if c == 1:
        n = input("enter the value : ")
        li.append(n)
    elif c == 2:
        if len(li) == 0:
            print("Empty Stack")
        else:
            p = li.pop()
            print(p)
            print(li)
    elif c == 3:
        if len(li) == 0:
            print("Empty Stack")
        else :
            print("Last stack value : ", li[-1])
    elif c == 4:
        print("Display Stack " , li)
    elif c == 5:
        break
    else :
        print("invalid Choice")
        