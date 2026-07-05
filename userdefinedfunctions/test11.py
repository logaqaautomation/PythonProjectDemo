
# list tuple range string set frozenset dictionary

def test(*a):
    print(a)

list1 = [10,20,30]
tuple1 = (10,20,30)
range1 = range(10,40,10)
string1 = 'cat'
set1 = {10,20,30}
frozenset1 = frozenset({10,20,30})
dictionary1 = {10:'apple', 20:'orange',30:'papaya'}

test(*list1)
test(*tuple1)
test(*range1)
test(*string1)
test(*set1)
test(*frozenset1)
test(*dictionary1)

print("-"*20)

def test2(a,b,c):
    print(a,b,c)

dictionary2 = {'a':10, 'b':20, 'c':30}

test2(**dictionary2) #unpacking the values
