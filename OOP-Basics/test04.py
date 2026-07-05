class Student:

    batch = "Morning Batch"

    @classmethod #decorator
    def display_class(cls): #takes cls as argument
        print(cls.batch)
        print(Student.batch)
        # Student.display_instance()
        # print(cls.fee) #error
        # print(self.fee)
        # print(Student.fee)

    def display_instance(self):
        self.fee=1000
        print(self.fee)
        # print(cls.batch) # this will fail
        print(Student.batch) # preferred way to access class variable
        print(self.batch) # instance has access to static pool so it works
        Student.display_class()


Student.display_class()

obj = Student()
obj.display_instance()

# Public data : College Name, College Address, College Registration id
# if you are going to use only class variables in a method => class method
#
# Private date: Student name, student id, student email id
# if you are going to use instance variable and/ or class variable = > instance method