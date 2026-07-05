class A:
    i = 10

class B(A):
    j = 20

class C:
    k = 30

class D(B,C):
    l = 40


print(A.i)
print(B.i)
print(D.i)
print("-"*10)

print(B.j)
print(D.j)

print("-"*10)

print(C.k)
print(D.k)

print("-"*10)
print(D.l)
