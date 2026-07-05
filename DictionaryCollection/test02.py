a = {'apple':2, 'mango':3}

b = dict({'banana':4, 'orange':5})

print(a)
print(b)

# --------------------
print("-"*20)

print(type(a))
print(id(a))

print(len(a))
print(len(b))

print(min(a))
print(max(a))
# print(sum(a)) TypeError: unsupported operand type(s) for +: 'int' and 'str'

# --------------------
print("-"*20)

a = {3:"apple", 1:"mango", 2:"banana"}
print(min(a))
print(max(a))
print(sum(a))

print(reversed(a))
for i in reversed(a):
    print(i, end=', ')

print()

print(sorted(a))
print(sorted(a,reverse=True))



# a = {3:"apple", 1:"mango", 2:"banana", 'orange':3}
# print(min(a))
# print(max(a))
# print(sum(a))