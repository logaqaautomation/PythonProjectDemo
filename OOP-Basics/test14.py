class A:
    def __new__(cls, *args, **kwargs):
        print("this is new method")
        instance = super().__new__(cls, *args, **kwargs)
        return instance


    def __init__(self):
        print("---instance is created----")
        self.i=20
        self.j=30

objA = A()
print(objA.i)
print(objA.j)