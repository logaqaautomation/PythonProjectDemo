def function_01(n):
    if n>0:
        print(n)
        n = n - 1
        function_01(n)
    else:
        return 1

# function_01(1) # 1
# function_01(2) #2, 1

function_01(10)
