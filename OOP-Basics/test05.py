class A:

    i = 10

    @classmethod
    def m_a(cls):
        print('this is a clss method: m_a')
        print("class variable: ", cls.i)


    @staticmethod
    def m_static():
        print('this is a static method: m_static')


    # instance method
    def m_b(self,x,y):
        self.i=x
        self.j =y
        print('this is a instance method: m_b')
        print('instance i variable value', self.i)
        print('instance j variable value',self.j)
        print('class i variable value', A.i)




A.m_a()
A.m_static()

obj = A()
obj.m_b(500,600)

A.i=100
A.m_a()

