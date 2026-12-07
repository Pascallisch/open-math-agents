from math import gcd
from itertools import product
from sympy import expand, symbols

menus=[]
for m in (8,3):
    keep=set()
    for a,x,y in product(range(m),repeat=3):
        if any(gcd(z,m)>1 for z in (a,x,y)) or (m==8 and a%4!=3):
            continue
        V=x**3*y**2
        Z=(1+x+x*x+x**3)*(1+y+y*y)
        S=2*a-3
        if (S*Z-2*a*V-a+1)%m:
            continue
        k=2*a*(x+y-1)-3*x*y
        j=S*(y*y+y+1)*x-2*a*y*y*(x-1)
        keep.update((K,J) for K in (1,3,5) for J in range(1,8) if (K-k)%m==0 and (J-j)%m==0)
    menus.append(keep)
    print(m,sorted(keep))
assert set.intersection(*menus)=={(3,1)}
x=symbols('x')
f,g=3*x**2-5*x-1,2*x**4-2*x**3+2*x*x-x-7
assert expand((-82*x**3+24*x**2-148*x-119)*f+(123*x-118)*g)==945
print('resultant obstruction 945 = 3^3 * 5 * 7')
