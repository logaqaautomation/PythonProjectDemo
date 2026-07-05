def add(a,b):
    print(a+b)

def mult(a,b):
    print(a*b)


def math_func(func_arg,a,b):
    func_arg(a,b)

math_func(add,3,5)
math_func(mult,3,5)