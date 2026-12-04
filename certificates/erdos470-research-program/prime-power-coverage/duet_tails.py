"""Exact c=1 high-prime intervals in Duet's 1155 family. Integer inequalities only."""
from math import isqrt
from sympy import primepi

CUT=300000000
def geo(q,e):return (q**(e+1)-1)//(q-1)

def prime(n):return n>=2 and all(n%d for d in range(2,isqrt(n)+1))

def last(pred):
    if not pred(2):return 1
    a,b=2,4
    while pred(b):a,b=b,b*2
    while a+1<b:
        m=(a+b)//2
        if pred(m):a=m
        else:b=m
    return a

def rows():
    firstmax=last(lambda q:2304*q**3>2310*(q-1)**3)
    for p in range(13,firstmax+1):
        if not prime(p):continue
        for a in range(1,6):
            H=1155*p**a;S=2304*geo(p,a)
            if S>=2*H:continue
            rmax=last(lambda q:S*q*q>2*H*(q-1)**2)
            for b in range(1,6):
                if a==b==1:continue
                L=max(p+1,1+last(lambda r:S*geo(r,b)>=2*H*r**b))
                def passes(r):return r<=rmax and S*geo(r,b)*(CUT+1)>2*H*r**b*CUT
                R=last(passes)
                for r in range(L,R+1):
                    if not prime(r):continue
                    h=H*r**b;s=S*geo(r,b)
                    lo=max(r+1,CUT+1)
                    for n0,s0 in [(1155*p**(a-1)*r**b,2304*geo(p,a-1)*geo(r,b)),
                                  (H*r**(b-1),S*geo(r,b-1))]:
                        if 2*n0<=s0:break
                        lo=max(lo,1+s0//(2*n0-s0))
                    else:
                        hi=(s-1)//(2*h-s)
                        if hi>=lo:yield p,a,r,b,h,s,lo,hi

def main():
    total=0
    for p,a,r,b,h,s,lo,hi in rows():
        count=int(primepi(hi)-primepi(lo-1))
        total+=count
        print(p,a,r,b,'interval',lo,hi,'primes',count,'E range',s-(2*h-s)*hi,s-(2*h-s)*lo,flush=True)
    print('previously outside sieve',total,flush=True)

if __name__=='__main__':main()
