def test(a,b,c):
    print(a,b,c)

list1 = [10,20,30]

# test(list1[0], list1[1], list1[2])

test(*list1) #unpacking and passing the parameter



def test2(*a): #packing the arguments
    print(a)
    for i in a:
        print(i, end=" ")
    print()

list2 = [10,20,30,40,50,60]

test2(*list2) #unpacking and passing the parameter

test2()