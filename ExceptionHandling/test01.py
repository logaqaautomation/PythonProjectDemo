import traceback


def f1():
    print("f1 starts")
    print (8/0)
    print("f1 ends")

def f2():
    print("f2 starts")
    f1()
    print("f2 ends")

def main():
    print("main starts")
    f2()
    print("main ends")

try:
 main()
except:
 print("Error is thrown while calling main")
 traceback.print_exc()
