a = [10,20,30,40,50]

# def f(x):
#     return x>20
#
# print(f(20)) # false
# print(f(40)) # true
#
# b = filter(f,a)
# b=list(b)
# print(b)

c = list(filter(lambda x:x>20,a))
print('c: ', c)

a = [1,2,3,4,5]

b = list(filter(lambda x:x%2!=0,a))
print('b: ',b)

b = list(filter(lambda x:x%2==0,a))
print('b: ',b)