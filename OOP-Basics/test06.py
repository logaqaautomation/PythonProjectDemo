class A:
    __i = 10 #class level private variable
    j=100

    def m1(self):
        self.__x = 10
        print("Class Private Variable i is:", A.__i)
        print("method private variable x is:", self.__x)
        self.__m2()

    def __m2(self):
        print("this is private method m2")



obj = A()
obj.m1()

#private method - can be access only with in the class
#private variable - can be accessed only with in the class


