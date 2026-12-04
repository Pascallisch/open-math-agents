"""Rational enclosures for the split-prime bound. Python standard library."""
from fractions import Fraction as F
from math import prod
from pathlib import Path

places = 10**23
def enclose(value, upward):
    n = value * places
    return F(-((-n.numerator)//n.denominator) if upward else n.numerator//n.denominator, places)

def log_unit(x):
    assert 1 <= x <= 2
    r = (x-1)/(x+1)
    if not r:
        return F(0), F(0)
    terms = 35
    total = 2*sum((r**(2*j+1)/(2*j+1) for j in range(terms)),F(0))
    error = 2*r**(2*terms+1)/((2*terms+1)*(1-r*r))
    return enclose(total,False), enclose(total+error,True)

log2_lo,log2_hi=log_unit(F(2))
def logs(x):
    x = F(x)
    assert x >= 1
    k = x.numerator.bit_length()-x.denominator.bit_length()
    if x < 2**k: k -= 1
    lo,hi = log_unit(x/(2**k))
    return lo+k*log2_lo,hi+k*log2_hi

def certify(small,Y,filename,expected_lines,expected_sum,min_count,min_digits):
    X=10**10
    c=F(7432,10**7)
    cap=F(52811,50000)
    target=F(1999999,10**6)
    data=(Path(__file__).resolve().parent/filename).read_text().splitlines()
    assert data[:2] == expected_lines
    fields=data[2].split()
    finite=F(int(fields[5]),int(fields[1]))
    assert finite==F(expected_sum,10**16)
    u,U=logs(X)
    v,V=logs(Y)
    error=c*(1/u-1/V+F(3,2*u*u)+1/(2*v*v))
    prime_mass=finite+logs(V/u)[1]/2+error+F(1,X)
    needed=logs(target/cap)[0]
    assert needed-prime_mass>F(2,10**6)
    theta=F(Y,2)-c*Y/v-small*logs(small)[1]
    count=(F(Y,2)-c*Y/v)/V-small+(F(1,2)-c/u)*(Y-X)/(V*V)
    digits=(4*theta-2*V)/logs(10)[1]
    assert count>min_count and digits>min_digits
    print('thresholds',small,'and',Y)
    print('log cost upper, scaled by 10^14:',(prime_mass*10**14).__ceil__())
    print('required log cost lower, scaled by 10^14:',(needed*10**14).__floor__())
    print('strict lower bound for count:',count.__floor__())
    print('strict lower bound for log10(N):',digits.__floor__())
cap=F(52811,50000)
certify(10**5,864000000000000000,'split-prefix.txt',
        ['interval 100000 10000000000','all 455042919 selected 227518068'],
        3463045129773578,10700000000000000,750000000000000000)
certify(10**7,125*10**23,'large-prefix.txt',
        ['interval 10000000 10000000000','all 454387932 selected 227190709'],
        1783274027703026,10**23,10**25)
menus=[[13499,26171,44171,52571,67931,75731],[13499,27581,44171,52571,57389,75731],[13499,27581,44171,52571,67931,75731]]
for row in menus:
    # Saturation applies at every exponent, and all three can allow 1709.
    a=prod(F(p,p-1) for p in [19,*row])
    a*=F(1709,1708)
    # 19 occurs to exponent two on the three reported supports.
    a*=F(19**3-1,19**3)
    assert a <= cap
print('all three retained supports fit the small part cap')
