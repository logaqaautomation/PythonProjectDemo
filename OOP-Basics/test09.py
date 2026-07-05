


class A1:
    def __init__(self):
        self.i = 100

class A2:
    def __init__(self):
        self.i = 10

class B(A1,A2):
    def __init__(self):
        self.j=20
        A1.__init__(self)
        A2.__init__(self)
        super().__init__()

objB = B()
print("-"*10)
print(objB.i)
print(objB.j)