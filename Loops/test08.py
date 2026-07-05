# while condition: => condition to be true
#    --statement 1
#    --statement 2

# print 1 to 5
i=1
while i<=5:
    print (i)
    i=i+1

# print values from 10 to 20 => with break and continue
print("-"*10)
i = 1
while i <= 25:
    if i<=10:
        i=i+1
        continue

    print(i)
    i = i + 1

    if i>20:
        break

# find the sum of n natural numbers (1,2,3,4 ... )
print("-"*10)
n = 10
i=1
sum = 0
while i<=n:
    sum = sum+i
    i = i+1

print(sum)


# find the factorial of numbers (1,2,3,4 ... )
print("-"*10)
n = 4
i=1
fact = 1
while i<=n:
    fact = fact*i
    i = i+1

print(fact)