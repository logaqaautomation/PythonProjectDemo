# Discount applies
# purchase >= Rs 1000
# regular customer gets 10% discount
# Membership customer gets 15% discount

# 1 for Regular customer and 2 for Membership customer
customer = 1
purchase = 800

if purchase>=1000:
    if customer == 1:
        print ('Discount:10%')
    else:
        print ('Discount:15%')
else:
    print('No discount')


if purchase>=1000 and customer == 1:
    print('Discount:10%')
elif purchase>=1000 and customer == 2:
    print('Discount:15%')
else:
    print('No discount')


# Condition for marriage
# Female >=18
# Male >=21

# Gender variable and Age Variable