a = {3:"apple", 1:"mango", 2:"banana"}

print(a[3])
# print(a[4]) KeyError: 4
print(a.get(2))
print(a.get(4))
print(a.get(4,'Papaya'))

print("-"*20)
all_keys = a.keys()
print(all_keys)
print(type(all_keys))
for key in all_keys:
    print(key, end=', ')

print()


print("-"*20)
all_values = a.values()
print(all_values)
print(type(all_values))

for value in all_values:
    print(value, end=', ')

print()

print("-"*20)
all_items= a.items()
print(all_items)
print(type(all_items))

for key, Value in all_items:
    print(key, Value, end=', ')

print()