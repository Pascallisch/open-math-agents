"""Rank-free Euler-product upper bound in the p² large-output branch."""
from fractions import Fraction as Q
from math import gcd,isqrt
from pathlib import Path

c=Q(8,35)
c0=Q(2,5)
def bounds_log_rational(x):
    # x in [1,2], exact inverse-hyperbolic-tangent series.
    t=(x-1)/(x+1)
    s=2*sum(t**(2*i+1)/(2*i+1) for i in range(14))
    return s,s+2*t**29/(29*(1-t*t))
lo2,hi2=bounds_log_rational(Q(2))
def log_upper(n):
    k=n.bit_length()-1
    return k*hi2+bounds_log_rational(Q(n,2**k))[1]
assert Q(693,1000)<lo2<=hi2<Q(694,1000)
lo10=3*lo2+bounds_log_rational(Q(5,4))[0]
assert Q(2302,1000)<lo10<log_upper(10)<Q(2303,1000)
hs=Q();hc=Q();pfx=0;mabs=0
for i in range(1,1001):
    ch=0
    if gcd(i,210)==1:
        hc+=Q(1,i);ch=1 if i%7 in (1,2,4) else -1
    hs+=Q(ch,i);pfx+=ch
    mabs=max(mabs,abs(pfx))
    assert abs(hs)<Q(11,10)
    assert hc>=c*log_upper(i+1)+c0
assert mabs<=4
assert abs(hs)+Q(16,1000)<Q(11,10)
assert hc-c*log_upper(1000)-Q(144,1000)>c0
# Absolute bound 11/10 on the partial character L-series; extra inert
# square-divisor sum is <=1+sum(n>=11)n^-2 <=11/10. Thus C<=121/100.

def sqrt_down(x):
    scale=10**8
    return Q(isqrt((scale**2*x.numerator)//x.denominator),scale)

def G_bound(log_lower):
    z=c*log_lower+c0
    sq=sqrt_down(z)
    upper_c0=sqrt_down(c0)+Q(1,10**8)
    return Q(10,11)*(Q(2,3)*(z*sq-c0*upper_c0)+c0*sq)

def best(n):
    x=10**n
    result=None
    for k in range(1,2*n+1):
        D=2**k
        if D>=x:
            break
        G=G_bound(Q(693*k,1000))
        B=D*(1+Q(694*k,1000))
        cost=2*Q(2304,1000)/(210*G)+2*B*B/(x-1)
        if result is None or cost<result[0]:
            result=(cost,k)
    return result

initial_file=Path(__file__).with_name('neighbor-seven-wheel.txt')
y,threshold,number,scale,weight=map(int,initial_file.read_text().split())
assert y==10**9 and threshold==10**6
# The finite wheel kept all three progressions. At most one entire
# t=6 mod 7 can contribute, including past the wheel.
initial=Q(weight,scale)+Q(1,y-1)
sum_upper=initial
for n in range(9,100):
    cost,k=best(n)
    # Ceiling before summing keeps denominator sizes small.
    ceil_cost=(cost.numerator*10**12+cost.denominator-1)//cost.denominator
    sum_upper+=Q(ceil_cost,10**12)
    if n in (9,20,50,99):print('decade',n,'log2(level)',k,'running upper',float(sum_upper))
assert sum_upper < Q(274,1000)
# n>=100, choose D=10^floor(2n/5). Then log D> (39/100)(2302/1000)n.
# G(D)>= (1/16)(log D)^1.5.
assert (Q(2,3)*Q(10,11))**2*c**3>Q(1,16)**2
d=Q(39,100)*Q(2302,1000)
analytic=2*Q(2304,1000)*16/(210*d*sqrt_down(d))*2/sqrt_down(Q(99))
assert analytic < Q(84,1000)
# Summed error <= sum 4(n+1)^2 *10^(-n/5), n>=100.
# Its ratio <= (102/101)^2*0.64 <2/3.
assert Q(64,100)**5>Q(1,10)
assert Q(102,101)**2*Q(64,100)<Q(2,3)
err=3*4*101**2*Q(1,10**20)
assert err<Q(1,10**12)
all_upper=sum_upper+analytic+err
assert all_upper<Q(36,100)
# e^.36 < 1.44; n>=1000 gives actual I(m)>1.4985.
x=Q(36,100)
assert 1+x+x*x/2+(x**3/6)/(1-x/4)<Q(144,100)
print('finite',initial,'first tail until 10^100',float(sum_upper))
print('infinite main',float(analytic),'infinite error',err)
print('all odd-exponent sigma log-index upper',float(all_upper))
