class A:

    def m1(self):
        print("class A - m1 method")

    def m2(self):
        print("Class A - m2 method")


class B(A):
    def m1(self):
        print("class B - m1 method")


objB = B()
objB.m1()
objB.m2()
