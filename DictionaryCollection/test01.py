a = {'apple':3, 'banana':5}
print(a)
print(type(a))
print(len(a))

#---------------------------------------
print("-"*20)
a = {'a':10,
     'b':11.5,
     'c':123j,
     'd':True,
     'e':None,
     'f':'Loganathan'
     }
print(a)

print("-"*20)
a = {'a':[10,20],
     'b':(20,30),
     'c':{40,50,60},
     'd':frozenset({10,20}),
     'e':range(3),
     'f':{'apple':3, 'mango':1}
     }
print(a)


# dictionary can stor all data types as values
print("-"*20)
a = {10:'a',
     11.5:'a',
     123j:'a',
     True:'a',
     None:'a',
     'Loganathan':'a'
     }
print(a)


print("-"*20)
a = {
     #[10,20]:'a', # TypeError: cannot use 'list' as a dict key (unhashable type: 'list')
     (20,30):'a',
     #{40,50,60}:'a', #TypeError: cannot use 'set' as a dict key (unhashable type: 'set')
     frozenset({10,20}):'a', #
     range(3):'a',
     #{'apple':3, 'mango':1}:'a' #TypeError: cannot use 'dict' as a dict key (unhashable type: 'dict')
     }
print(a)

print("-"*20)
a = {'a':10,'b':2}
print(a)
print (a['a'])
a['a'] = 300
print (a['a'])
print(a)