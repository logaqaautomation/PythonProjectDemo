a = {3:"apple", 1:"mango", 2:"banana"}

a[4] = 'Orange'
a[5] = 'Grapes'
a[1] = 'Papaya' # it overwrites
print(a)

print("-"*20)
a = {3:"apple", 1:"mango", 2:"banana"}
a.setdefault(4,'Orange')
a.setdefault(5,'Grapes')
a.setdefault(1,'Papaya') # will not overwrite
print(a)

print("-"*20)
a = [10,20]
b = [30,40]
a.extend(b)
print(a)

a = {'orange': 1, 'apple':3}
b = {'papaya':4, 'banana':5}
a.update(b)
print(a)

print("-"*20)
a = {'orange': 1, 'apple':3}
b = {'papaya':4, 'banana':5,'orange': 20}
a.update(b)
print(a)

print("-"*20)
a ={}
print(a)

a[10] = 'Ten'
print(a)

a[20] = 'Twenty'
print(a)

a[30] = 'Thirty'
print(a)

print('popped value: ', a.pop(30))
print('a dictionary: ', a)

print('popped item value: ', a.popitem())
print('a dictionary: ', a)

a.clear()
print(a)

# a.popitem() KeyError: 'popitem(): dictionary is empty'

a.clear()
print(a)

print("-"*20)
a = {3:"apple", 1:"mango", 2:"banana"}
b = a
c = a.copy()

b.clear()

print(a)
print(b)
print(c)

