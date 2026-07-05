
# syntax for lambda is
# lambda arg_list: return statement

# we can't have multi line or multi return statements in lambda

test = lambda arg:print(arg)

test(200)

def sum_func(a,b):
    return a+b

result = sum_func(10,20)
print(result)

result_01 = lambda a,b:a+b
print(result_01(40,80))ð