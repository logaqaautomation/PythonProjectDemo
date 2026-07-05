a = {10,20,30,10,20}

print(a,type(a),len(a))

print("-"*20)

a = {10,20,30}
a.add(40)
print(a)

print("-"*20)
a = {10,20,30}
a.remove(30)
print(a)

# print("-"*20)
# a = {10,20,30}
# a.remove(40) #KeyError
# print(a)

print("-"*20)
a = {10,20,30}
a.discard(30)
print(a)

print("-"*20)
a = {10,20,30}
a.discard(40)
print(a)


print("-"*20)
a = {10,20,30}
a.clear()
print(a)


print("-"*20)
a = {10,20,30}
a.pop()
print(a)

print("-"*20)
a = []
print('empty list: ', a, type(a))

a = ()
print('empty tuple: ', a, type(a))

a = {}
print('empty dictionary: ', a, type(a))

a = set()
print('empty set: ', a, type(a))

a = frozenset()
print('empty frozenset: ', a, type(a))


# --------------------------------------------------

a = {10,20,30,40}
b = {30,40,50,60}
c = {10,20}

c = a.union(b)
print(c)

c = a.intersection(b)
print(c)

c = a.symmetric_difference(b)
print(c)

c = a.difference(b)
print(c)

a = {10,20,30,40}
b = {10,20}

d = b.issubset(a)
print(d)

d = a.issuperset(b)
print(d)

a ={10,20,30,40}
b = a
b.clear()
print(a)

a ={10,20,30,40}
b = a.copy()
b.clear()
print(a)
