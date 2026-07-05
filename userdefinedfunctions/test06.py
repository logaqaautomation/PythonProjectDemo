def add(a,b):
    c = a+b
    return c

result = add(3,4)
print(result)


def add_multiply(a,b):
    c = a+b
    d = a*b
    return c,d # return values will packed into tuple and returned


result = add_multiply(3,4)
print(result)
print(result[0])
print(result[1])