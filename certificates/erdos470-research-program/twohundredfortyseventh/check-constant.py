from fractions import Fraction as Q
from decimal import Decimal, localcontext
from math import factorial

# For t=(a-1)/(a+1)>0, log(a)=2 sum_{j>=0} t^(2j+1)/(2j+1).
def log_lower(a):
    t=(a-1)/(a+1)
    return 2*sum(t**(2*j+1)/Q(2*j+1) for j in range(20))

z=log_lower(Q(2))**2/12+log_lower(Q(3,2))**2/24
lb=4*sum(z**j/Q(factorial(j)) for j in range(8))
assert lb>Q(419,100)
with localcontext() as ctx:
    ctx.prec=35
    J=Decimal(2).ln()**2/6+(Decimal(3)/2).ln()**2/12
    for rho in (Decimal(1)/2,Decimal(3)/8):
        print('rho',rho,'threshold',(Decimal(2).ln()/rho+rho*J).exp())
print('Positive partial series certify the 4.19 floor.')
