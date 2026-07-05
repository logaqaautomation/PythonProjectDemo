a = [10,20,30,40]  # homogeneous list
b = [10,'Loganathan', 3.4,'B',"Hi"]  # hetro-geneous list

c = ['Apple', 'Orange', 'Banana', 'Strawberry']
d = [20,10,40,30]

print(a)
print(b)

print(a[0])
print(b[1])

print(type(a))
print(type(a[0]))
print(type(b))
print(type(b[1]))

print(id(a))
print(id(a[0]))
print(id(b))
print(id(b[1]))

print("-"*10)
print(len(a))
print(len(b))

print("-"*10)
print(min(a)) # min works only homogeneous list
#print(min(b)) # => it doesn't print anything and it gives error
print(min(c))

print("-"*10)
print(max(a)) # min works only homogeneous list
#print(max(b)) # => it doesn't print anything and it gives error
print(max(c))

print("-"*10)
print(sum(a))
#print(sum(c)) TypeError: unsupported operand type(s) for +: 'int' and 'str'

print("-"*10)
print(sorted(d))
print(sorted(c))

print("-"*10)
print(sorted(d,reverse=True))
print(sorted(c,reverse=True))

print("-"*10)
newList = reversed(a)
print(a)
print(newList)

for i in a:
    print(i)
print("-"*10)
for i in newList:
    print(i)