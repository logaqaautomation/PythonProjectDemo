list1 = [10,20,20,30,40,20,50,20]

count = list1.count(20)
i =1
while(i<=count):
    list1.remove(20)
    i+=1

print(list1)

print("-"*10)

for i in range(list1.count(20)):
    list1.remove(20)

print(list1)

print("-"*10)
list1 = [var for var in list1 if var!=20]
print(list1)
