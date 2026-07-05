
# print()
# len()
# min() => function
# obj.function() => method

list1 = [1,2,3]
list1.append(4)
print(list1)

print("-"*10)

list1= [10,20,30,40]
list1.insert(1,15)
print(list1)


print("-"*10)
list1= [10,20,30,40]
list1.insert(0,5)
print(list1)

print("-"*10)
list1= [10,20,30,40]
list1.insert(4,50)
print(list1)

print("-"*10)
list1= [10,20,30,40]
list1.remove(20)
print(list1)

print("-"*10)
list1= [10,20,30,40,20]
list1.remove(20)
print(list1)

print("-"*10)
list1= [10,20,30,40,20]
list1.pop(0)
print (list1)

print("-"*10)
list1= [10,20,30,40,20]
list1.pop()
print (list1)

print("-"*10)
list1= [10,20,30,40,20]
list1.pop()
print (list1)


# print("-"*10)
# list1= [10,20,30,40,20]
# list1.remove(50) # x not in list
# print(list1)

# print("-"*10)
# list1= [10,20,30,40,20]
# list1.pop(10) # IndexError: pop index out of range
# print (list1)


print("-"*10)
list1= [10,20,30,40,20]
print (list1.count(20))