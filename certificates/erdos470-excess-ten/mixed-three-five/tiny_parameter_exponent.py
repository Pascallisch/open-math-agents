"""Lift every allowed t up to 10,000 through the forced 2-adic modulus at k≥102."""
from math import gcd
def initial(t):
    a=0
    for bits in range(4,102):
        m=1<<bits
        if t*pow(25,a,m)%m!=5:a+=1<<(bits-4)
        assert t*pow(25,a,m)%m==5
    step=1<<98
    if not a:a=step
    for j in range(3):
        b=a+j*step
        if (5*pow(25,b,9)-1)*t%9==1:return b
    raise ArithmeticError('missing modulo-nine class')
def main():
    vals=[(initial(t),t) for t in range(13,10001,24) if t%5]
    a,t=min(vals)
    print('parameters',len(vals),'minimum exponent',a,'at t',t,'strict decimal power lower bound on n',2*a)
if __name__=='__main__':main()
