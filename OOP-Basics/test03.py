class Student:

    batchname = "morning batch" # class variable

    def __init__(self):
        self.id=100 #instance variable

    def studentdetails(self): #instance method it takes self as argument
        self.fee = 1000 # instance variable / object variable

        print(self.batchname)
        print(Student.batchname) # preferred
        print(self.fee)



# print(Student.batchname)
# # Student.batchname = "Evening Batch"
# # print(Student.batchname)
#
objStudent1 = Student()
# print(objStudent1.id)
#
# objStudent1.id = 200
# print(objStudent1.id)

objStudent1.studentdetails()