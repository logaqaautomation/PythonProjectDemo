from functools import reduce

a = [10,20,50,30,40]
Sum_of_List = 0

# def f_a(x,y):
#     return x+y
#
# b = reduce(f_a,a)
# print(b)

# Sum_of_List= reduce(lambda x,y:x+y,a)
# print(Sum_of_List)






big_element = reduce(lambda x,y:x if (x>y) else y, a)
print('big_element: ', big_element)
