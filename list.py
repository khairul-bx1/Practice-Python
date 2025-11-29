

# li = ["beex", 10, 20, 30]
# print(li)
# print(li[1])
# li[1] = 100
# print(li[1])
# li = ['beex', 10, 20, 30, 40]
# print(li[0::2])
# print(li[3:])
# print(li[-1::-1])



# li = [10, 20, 30, 40, 50]
# t = len(li)
# for a in range(t) :
#     print(li[a])
# for a in li:
#     print(a)
# for a in range(t-1, -1, -1):
#     print(a, li[a])




# List function ----------------------------------------------------
# del , pop, remove, clear , insert, append, extends , count, max, min, sort, reverse, index, zip

# li = [10, 20, 30, 40]
# del li[1]
# print(li)
# print(li.pop(2))
# print(li)
# li.remove(40)
# print(li)
# li.clear()
# print(li)


# li = [10, 20, 30, 40]
# li.insert(0, 50)
# print(li)
# li.append(70)
# print(li)
# n  = [200, 300]
# li.append(n)
# print(li)
# li.extend(n)
# print(li)

# li = []
# for a in range(1, 101) :
#     li.append(a)
# print(li)

# n = [m for m in range(1, 101) if m % 2 == 0]
# print(n)
# s = 'beex'
# d = [ g for g in s]
# print(d)


# li = [10, 20, 30, 40, 50]
# print(li.count(10))
# print(max(li))
# print(min(li))
# li = ["helo", 'beex']
# print(max(li))

# li = [10, 1, 67, 20, 30, 40, 50]
# li.sort()
# print(li)
# li.reverse()
# print(li)
# a = li.index(67)
# print(a)

# li = [10, 20, 30, 40]
# l1 = [1, 2, 3, 4]
# t = len(li)
# for a,b in zip(li, l1) :
#     print(a, b)
# print("-" * 50) 
# for h in range(t) :
#     print(li[h], l1[h]) 



# n = input("enter the value : ").split()
# print(n)
# l = []
# for a in range(1, 4) :
#     n = input("enter the value " + str(a) + ": ")
#     l.append(n)
# print(l)


# myList = ['banana', 'apple', 'cherry']
# print(myList)
# myList.append('mango')
# print(myList)
# myList.insert(1, 'blueberry')
# print(myList)
# myList.pop()
# print(myList)
 
 
 
 
 
 
# combine list using the * operator ---------------------------------
 
# li1 = [10, 20]
# li2 = [20, 30]
# combined = [*li1, *li2, 50]
# print(combined)

# pets = ['dog', 'cat', 'fish'] 
# pets.insert(1, 'parrot')
# print(pets) 
 
 
# base = ['car', 'bike'] 
# extras = ['bus', 'train']
# base.extend(extras)
# print(base)

# animal = ['liion', 'tiger', 'bear', 'elephant']
# animal[1:3] = ['zebra', 'giraffe']
# print(animal)

# items = [20, 10, 30]
# sorted_items = sorted(items)
# print(sorted_items)
# items.sort()
# print(items)


