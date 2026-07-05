# calculate the sum of natural numbers using recursive function

def sum_natural(n):
    if n>0:
        return n+sum_natural(n-1)
    else:
        return 0

result = sum_natural(4)
print('sum of natural numbers', result)


# calculate the factorial of a given number using recursive function

def factorial_01(n):
    if n>0:
        return n*factorial_01(n-1)
    else:
        return 1

result = factorial_01(4)
print('factorial', result)