# map

sides_square = [1,2,3,4,5]
print(sides_square)
# area_square =[]
#
#
# def square(x):
#     return x * x
#
#
# area_square = list(map(square,sides_square))
# print(area_square)

area_square = list(map(lambda x:x*x,sides_square))
print(area_square)

usd = [25,70,80,110]
print('usd: ', usd)
INR = []

cr = 91 # 1 usd is 91 INR

INR = list(map(lambda x:x*cr,usd))
print('INR: ', INR)

lower_case = ['appple','banana', 'orange']

upper_case = list(map(lambda x:x.upper(), lower_case))
print('lower_case: ', lower_case)
print('upper_case: ', upper_case)