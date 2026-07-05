class A:
    @classmethod
    def m_A(cls):
        print("A class method")

    def addition(self, a, b):
        return a + b

class B(A):
    @classmethod
    def m_B(cls):
        print("B class method")

    def subtraction(self, a, b):
        return a - b


B.m_A()
B.m_B()

objB = B()

print(objB.addition(10,20))
print(objB.subtraction(30,20))