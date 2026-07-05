def test(a=0,b=0,c=0):
    print(a,b,c)


test(1,2,3)
test(1,2)
test(1)

test(a=1,c=3)


def test2(a,b,c):
    print(2*a,2*b,2*c)

test2(a=2,b=3,c=4)

test2(b=15,a=12,c=4)