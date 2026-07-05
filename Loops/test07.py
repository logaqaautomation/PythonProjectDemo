# square

for i in range(5):
    for j in range(5):
        print('*',end='  ')
    print() #=> default end has next line character

print('-'*15)

for i in range(5):
    print('*  '*5)


# triangle
print('-'*15)
for i in range(6): # 0 to 4
    for j in range(i): #range(0) => empty collection, range(1) => o, range(2) => 0,1 ...
        print('*', end='  ')
    print()  # => default end has next line character

print('-'*15)
for i in range(6):
    print('*  '*i)
