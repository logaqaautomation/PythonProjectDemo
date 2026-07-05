# print the 2 table
# 2 X 1 = 2
# 2 X 2 = 4
# 2 X 3 = 6

a = range(1,11,1)

for i in a:
    prod = 2 * i
    #string = "2 X " + str(i) + " = " + str(prod)
    string = f'2 X {i} = {prod}'
    print (string)



