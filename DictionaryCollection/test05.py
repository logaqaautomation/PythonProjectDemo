
a = [10,20,30,10,40,30,20,20,10,40,10]

d={}
for i in a:
    d.setdefault(i, a.count(i))

print(d)

for k,v in d.items():
    print(k,v)
