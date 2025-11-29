

# Create a list of first 20 natural numbers.

# li = list(range(1,20+1))
# print(li)


# Reverse a list without using [::-1].

# li = input("enter list spearate by comma : ").split(",")
# rev_list = []
# for l in range(len(li) - 1, -1, -1):
#     rev_list.append(li[l])
# print(rev_list)

# Find the length of a list manually (no len()).

# li = [10, 20, 30, 40]
# count = 0
# for _ in li:
#     count += 1
# print("length : ", count)

# Find the sum of all elements in a list.

# li = [1, 2, 3]
# sum = 0
# for l in li:
#     sum += l
# print(sum)

# Count how many even and odd numbers are in a list.

# li = [1, 2, 3, 4, 5]
# even_count = 0
# odd_count = 0
# for l in li:
#     if l % 2 == 0:
#         even_count += 1
#     else :
#         odd_count += 1
# print("Even : ", even_count)
# print("Odd : ", odd_count)

# Find the maximum and minimum element manually (no max()/min()).

# li = [10, 20, 30, 40, 50]
# max_el = li[0]
# min_el = li[0]
# for l in li:
#     if l > max_el:
#         max_el = l
#     if l < min_el:
#         min_el = l
# print(max_el)
# print(min_el)

# Remove duplicates from a list.

# li = [10, 10, 20, 30]
# remove = set()
# seen = []
# for l in li:
#     if l not in remove:
#         seen.append(l)
#         remove.add(l)
# print(seen)

# Check if a list is a palindrome.

# li = [1, 2, 1]
# rev = li[::-1]
# if li == rev:
#     print("palindrome")
# else:
#     print("Not palindrome")

# Merge two lists into a third list.

# li1 = [10, 20, 30]
# li2 = [40, 50, 60]
# li3 = [*li1, *li2]
# print(li3)

# Rotate a list by k elements.

# li = [10, 20, 30, 40, 50]
# k = 1  
# rotated = li[k:] + li[:k]
# print("Rotated list:", rotated)

# Find the second largest number in a list.

# li = [10, 20, 30, 40, 50]
# first_max = max(li)
# second_max = None
# for x in li:
#     if x != first_max:
#         if second_max is None or x > second_max:
#             second_max = x
# print(second_max)