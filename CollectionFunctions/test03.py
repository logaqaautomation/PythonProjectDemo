a = [10,20,30,40] # homogeneous or hetro => it can have duplicates

a = [10,20,10,10] # the order is preserved
print(a)
print (a[3])
print( a[0:3:1])

a = {10,20,10,10,30,50,70,90}
print(a)
# print(a[2])
# {50, 20, 90, 70, 10, 30}

#it will not allow duplicates
# the order is not preserved
# can not use index to retrieve data
# since we can not use index, slicing is not possible

# immutable - can't be changed [tuple, frozenset and string]

# list, set => can be changed (mutable) => it is not hashable


a = {5,10,20,10,2,10,100,30,50,70,90}
print(a)

print(id(a))

print(type(a))

print(min(a))

print(max(a))

b ={1,2,3}
print(sum(b))

print('len of a: '+ str(len(a)))
print('len of b: '+ str(len(b)))

print(sorted(a))
print(sorted(a,reverse=True))

a = [3,6,5,8,2,9]
print(reversed(a))
for i in reversed(a):
    print(i, end=' ')
print()

a = {3,6,5,8,2,9}
a = list(a)
print(reversed(a))
for i in reversed(a):
    print(i, end=' ')
print()


a = [10,20,30]
print('before: ',a)
a[1] = 50
print('after: ',a)




a = {10,20,30}
a.add(40)
print(a)

a = {10,20,30,50}

for i in a:
    print(i)

a = [var+10 for var in a]
print(a)