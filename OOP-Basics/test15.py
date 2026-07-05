class Student:

    def __init__(self,id,name,ph):
        self.name = name
        self.id = id
        self.ph = ph

    def __str__(self):
        return(f"{self.id}-{self.name}-{self.ph}")

    def __eq__(self,other):
        if self.ph == other.ph:
            return True
        else:
            return False

obj_1 = Student(1,"Akash",1234)
obj_2 = Student(2,"Akash A",1234)

print(obj_1)
print(obj_2)

print(obj_1 == obj_2)