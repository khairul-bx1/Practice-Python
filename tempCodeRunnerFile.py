s = input("enter string : ")
result = ""
order = set()
for ch in s:
    if ch not in order:
        result += ch
        order.add(ch)
print(order)

