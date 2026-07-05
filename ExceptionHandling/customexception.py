class MyError(Exception):
    def __init__(self,age):
        self.age = age
        self.message = f"the given age {age} is less than 18"
        super().__init__(self.message)

def checkAge(age):
    if (age>18):
        print("you are eligible")
    else:
        obj = MyError(age)
        raise obj


checkAge(20)
