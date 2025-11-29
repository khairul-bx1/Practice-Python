





li = []
while True:
    c = int(input('''
              1. Push elements
              2. Pop First elements
              3. Front Element
              4. Last elements
              5. Display Stack
              6. Exit
              '''))
    if c == 1:
        n = input("enter the value : ")
        li.append(n)
    elif c == 2:
        if len(li) == 0:
            print("Empty Queue")
        else:
            del li[0]
            print(li)
    elif c == 3:
        if len(li) == 0:
            print("Empty Queue")
        else :
            print("First Queue value : ", li[-1])
    elif c == 4:
        if len(li) == 0:
            print("Empty Queue")
        else :
            print("Last Queue value : ", li[0])
    elif c == 5:
        print("Display Queue", li)
    elif c == 6:
        break
    else :
        print("Invalid Choice ")