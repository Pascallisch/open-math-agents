"""Necessary conditions for exact cancellation for two prime powers at positive excess."""
from math import isqrt
from sympy import cyclotomic_poly, factorint, totient, n_order

def theta(j):
    if j%2: return 2*j
    return j//2 if j%4==2 else j

def test_order(m,n):
    if n>m:
        return m if m%theta(n)==0 else n
    if m>n:
        return m if n%theta(m)==0 else theta(m)
    assert m%2
    return n

def geom(d,k):
    return (d**(k+1)-1)//(d-1)

def orders_lim(E):
    t=2
    while 2**t<4*E*(t+1):
        t+=1
    return 4*(t-1)**2

def valuation(number,p):
    count=0
    while number%p==0:
        count+=1
        number//=p
    return count

def survivors(E):
    bound=orders_lim(E)
    by_order={}
    for j in range(3,2*bound+1):
        t=int(totient(j))
        if 2**t<4*E*(t+1):
            by_order[j]=t
    out=[]
    for d in range(2,isqrt(3*E)+3,2):
        if d>=4 and (d-1)**2>=3*E:continue
        for m in range(2,bound+1):
            for n in range(2,bound+1):
                a,b=m-1,n-1
                if m==n and m%2==0:
                    if (d*d-1)**a<=E and E%((d*d-1)**a)==0 and all(valuation(E,p)>=a*h+valuation(m,p) for p,h in factorint(d*d-1).items()):
                        out.append((d,a,b))
                    continue
                j=test_order(m,n)
                if j not in by_order or d**by_order[j]>=4*E*(by_order[j]+1):continue
                assert j>=max(m,n)/2 and j>=3
                ns=(n%j==0)
                ms=(m%theta(j)==0)
                assert ns!=ms
                prim=[p for p in factorint(int(cyclotomic_poly(j,d))) if n_order(d,p)==j]
                if all((a*valuation(geom(d,b),p) if ns else b*valuation(geom(-d,a),p))<=valuation(E,p) for p in prim):
                    out.append((d,a,b))
    return out

if __name__=='__main__':
    for E in (2,4,6,8,10,12,14,16,18,20,22,24,26,28,30):
        print(E,survivors(E),flush=True)
