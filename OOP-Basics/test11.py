class A:

    def __init__(self,name,id,ph):
        self.name = name
        self.id = id
        self.ph = ph
    def __str__(self):
        return (f"{str(self.id)}-{self.name}-{str(self.ph)}")
    def __eq__(self,other):
        return self.ph == other.ph

obj1 = A("Akash",1,123)
obj2 = A("Akash R",2,123)

print(obj1)
print(obj2)

print(obj1==obj2)