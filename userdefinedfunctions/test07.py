# factorial of n

def func_factorial(n):
    f = 1
    for i in range(n,0,-1):
        f = f*i
    return f


print(func_factorial(3))
print(func_factorial(5))
print(func_factorial(4))
print(func_factorial(6))
print(func_factorial(8))