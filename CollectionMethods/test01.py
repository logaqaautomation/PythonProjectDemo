a = [10,20,30,40,20,20]
print (a.count(20))

print("-"*15)
a = [10,"Loganathan",30,"Loganathan",20,20]
print (a.count("Loganathan"))

print("-"*15)
a = [10,"Loganathan",30,"Loganathan",20,20,40,40,50,20]
print (a.index(20))
print("-"*15)
start = 0
for i in range(a.count(20)):
    start = a.index(20,start)
    print (start)
    start = start + 1

a.index(20)
a.index(20,6)

print("-"*15)
a = [10,20,30,40]
print('before clear:', a)
a.clear()
print('after clear:', a)

print("-"*15)
a = [10,20,30,40]
print('before pop:', a)
a.pop()
print('after pop:', a)

print("-"*15)
a = [10,20,30,40]
print('before pop: ', a)
for i in range(len(a)):
    a.pop()
print('after pop: ', a)

print("-"*15)
a = [20,30,10,40]
a.sort()
print(a)

print("-"*15)
a = [20,30,10,40]
a.reverse()
print(a)


print("-"*15)
a = [20,30,10,40]
a.sort(reverse=True)
print(a)


print("-"*15)
a = [10,20,30,40]
a.append(50)
print(a)

print("-"*15)
a = [10,20,30,40]
b = [10,20,30,40]
a.append(b)
print(a)
print(a[4])
print(a[4][0])

print("-"*15)
a = [10,20,30,40]
b = [10,20,30,40]
a.extend(b)
print(a)

print("-"*15)
a = [10,20,30]
b = a
print(id(a))
print(id(b))
b[0] = 40
print(a)

print("-"*15)
a = [10,20,30]
b = a.copy()
print(id(a))
print(id(b))
b[0] = 40
print(a)
print(b)


print("-"*15)
a = (10,20,30)  #tuple
print(a)
a= (10,)
print(a)

print("-"*15)
a = (10,20,30)
b= tuple([10,20,30])
print(a)
print(b)

print("-"*15)
a = (10,20,30)
b = sorted(a,reverse=True)
print(b)

print("-"*15)
a = (10,20,30)
x,y,z = a
print (x,y,z)

print("-"*15)
a = (10,20,30,40)
x,*y,z = a
print (x,y,z)

print("-"*15)
a = (10,20,30,40)
print(a[0:3:2])

print("-"*15)
a = (10,20,30,40)
print(a[-1:-3:-1])

