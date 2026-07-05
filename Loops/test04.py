#break
#continue

for i in range(5): #0 to 4
    print(i)
    break
    print(4)

print('-'*15)
for i in range(5): #0 to 4
    print(i)
    if i==3:
        break
        print("Hello")


print('-'*15)

a = [3,8,10,15,20,66,99,12,14,12,14]

for i in a:
    if i<10 or i>20:
        continue
    print (i)


print('-'*15)

listStudent = ['Ravi', 'Ram', 'Thoufiq', 'Navya']

for i in listStudent:
    print (i)
    if i=='Ravi':
        print('found')
        break