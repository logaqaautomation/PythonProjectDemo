def test(operation,a,b):
    if operation == "add":
        return a+b

    if operation == "mul":
        return a*b

    return "operation is not supported"


result = test("add", 2,3)
print(result)

result = test("mul", 2,3)
print(result)

result = test("div", 2,3)
print(result)