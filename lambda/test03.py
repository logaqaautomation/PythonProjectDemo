from functools import reduce

a = [10,20,30,40,50]
print('a: ', a)

b = []
for i in filter(lambda x:x>20,a):
    b.append(i)

print('b', b)

c = map(lambda x:x*2,a)
print('c: ', c)
c=[]
for i in map(lambda x:x*2,a):
    c.append(i)

print('c: ', c)

d = reduce(lambda x,y:x+y,a)
print('d: ', d)

