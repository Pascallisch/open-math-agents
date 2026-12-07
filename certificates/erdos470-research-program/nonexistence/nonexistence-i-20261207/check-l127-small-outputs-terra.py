from math import isqrt
L=127
for value,expected in [(L,False),(3*L,True),(3*L**2,False)]:
 d=4*value-3; s=isqrt(d)
 assert (s*s==d)==expected
 if expected: assert (s-1)//2==19

floors=[11,56,284,1431,7193,36160,181764,913644]
def phi7(x): return sum(x**i for i in range(7))
for j,n in zip(range(3,18,2),floors):
 assert phi7(n)<L**j<phi7(n+1)
print('d=3 exact discriminants and eight d=7 integer brackets passed')
