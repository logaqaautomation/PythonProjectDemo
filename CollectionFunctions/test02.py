a = 10
b = 20
c = 30

print (a)
print (b)
print (c)

print("-"*10)
# x=10;y=20;z=40

x, y, z = 40, 50, 60
print (x)
print (y)
print (z)

# print("-"*10)
# x, y, z, p = 40, 50, 60 ValueError: not enough values to unpack (expected 4, got 3)

# print("-"*10)
# x, y, z = 40, 50, 60, 70 ValueError: too many values to unpack (expected 3, got 4)
print("-"*10)
x, y, *z = 10, 20, 30, 40, 50, 60, 70
print(x)
print(y)
print(z) #- List

print("-"*10)
list = [20,40,60]
x,y,z = list
print (x, y, z)

# print("-"*10)
# list = [20,40,60]
# x,y = list
# print (x, y, z)


# print("-"*10)
# list = [20,40,60]
# x,y,z,p,q = list
# print (x, y, z)

print("-"*10)
list = [20,40,60,80,100,120,140]
x,y,*z = list
print (x, y, z)
print(type(z))

print("-"*10)
list = [20,40,60,80,100,120,140]
x,*y,z = list
print (x, y, z)
print(type(y))

print("-"*10)
list = [20,40]
x,*y,z = list
print (x, y, z)
print(type(y))


print("-"*10)
list = [20,40,60,80]

print(list[0],list[-4])
print(list[1],list[-3])
print(list[2],list[-2])
print(list[3],list[-1])

# index -1, -2, -3 .. until the first element of the list
# -1 index represents the last element


#slicing
print("-"*10)
list = [1,2,3,4,5,6,7,8]

print(list[4:7:1])
print(list[4:7])