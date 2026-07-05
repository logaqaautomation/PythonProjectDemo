def func1(n):
    if n>0:
        print(n)
        func1(n-1)
    else:
        return 1
func1(3)