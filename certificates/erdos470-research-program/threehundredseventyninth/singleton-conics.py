"""Elementary conic reduction at a singleton and a square, including the negative-norm orbit check."""
from math import isqrt
from sympy import symbols, expand

r,t=symbols('r t')
for j in (2,4):
    q=6*t**2+(3-2*j)*r*t-2*j*r*r-2*(j-2)*t-(2*j-1)*r-j
    assert expand((j+3*r*(t+1))*(2*t+r+1)-2*(r+t)*(j*r*r+3*t+r+2)-(r-1)*q)==0
    assert expand(2*(r+t)*(3*t-j*r-(j-2))- (j+3*r*(t+1)) - q)==0
    print('J',j,'normalized conic',expand(q))
    if j==2:
        assert not [(i,k) for i in (1,2) for k in (1,2) if q.subs({r:i,t:k})%3==0]
    else:
        assert expand((217*r+104)**2-217*(12*t-5*r-4)**2+13488+5208*q)==0
D=217
C=13488
m,n=3844063,260952
assert m*m-D*n*n==1
ymax=isqrt(C*(2*m+2)//(4*D))
seeds=[]
for y in range(1,ymax+1):
    sq=D*y*y-C
    if sq<0: continue
    x=isqrt(sq)
    if x*x==sq:
        seeds.extend((z,y) for z in {x,-x})
print('reduced positive y upper bound',ymax,'superset of seeds',sorted(seeds,key=lambda p:(p[1],p[0])))
assert D*n%2604==0 and n%12==0
assert m%2604==559 and m%12==7 and pow(m,2,2604)==1 and pow(m,2,12)==1
possible=[]
for x,y in seeds:
    for power in (0,1):
        xres=x*pow(m,power,2604)%2604
        yres=y*pow(m,power,12)%12
        if (xres-104)%217==0:
            rres=(xres-104)//217 % 12
            obstruction=(yres+5*rres+4)%12
            print('seed/parity',x,y,power,'r mod 12',rres,'y mod 12',yres,'obstruction mod 12',obstruction)
            if obstruction==0: possible.append((x,y,power))
assert not possible
