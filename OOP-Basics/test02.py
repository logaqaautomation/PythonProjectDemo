class Student:
    def __init__(self,id,name):
        self.id = id
        self.name = name

    def display(self):
        print(self.id)
        print(self.name)

objStudent1 = Student(1,"Loganathan")
objStudent2 = Student(2,"Ram")


objStudent1.display()
objStudent2.display()
objStudent1.display()
objStudent2.display()

# Student() => Constructor
# Whenever we call the constructor 1. __new__ method is called and __init__ method is called
# dunder method --> double underscore method / special method / magic method