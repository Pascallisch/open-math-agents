"""Find and certify a first-abundance instance requiring both exact threshold rows."""
from itertools import combinations,product
from math import isqrt,prod
from pathlib import Path
from runpy import run_path
rectangle=run_path(str(Path(__file__).with_name('exact-row-rotation.py')))['rectangle']

def factor(n):
    out=[]
    for p in range(2,isqrt(n)+1):
        e=0
        while n%p==0:n//=p;e+=1
        if e:out.append((p,e))
        if n==1:break
    return out+([(n,1)] if n>1 else [])

def ds(n):
    d=[1]
    for p,e in factor(n):d=[x*p**j for x in d for j in range(e+1)]
    return sorted(d)
def reach(D,T):
    mask=(1<<(T+1))-1;s=1
    for d in D:
        if d<=T:s=(s|(s<<d))&mask
    return s
def chunks(s):
    a=0
    while s:
        t=(s&-s).bit_length()-1
        s>>=t;a+=t
        n=(s^(s+1)).bit_length()-1
        yield a,a+n-1
        a+=n;s>>=n
def witness(a,D):
    prev={0:()}
    for d in D:
        prev.update({t+d:xs+(d,) for t,xs in list(prev.items()) if t+d<=a and t+d not in prev})
        if a in prev:return prev[a]
    assert False
OMEGA=2_000_001
sig=[0]*(OMEGA//2+1)
for p in range(1,OMEGA,2):
    for m in range(p,OMEGA,2*p):sig[m//2]+=p
tested=0
for N in range(3,OMEGA,2):
    E=sig[N//2]-2*N
    if E<9 or E>30000:continue
    fac=factor(N)
    if any(sig[(N//p)//2]>=2*(N//p) for p,_ in fac):continue
    for (p,a),(q,d) in combinations(fac,2):
        C=N//(p**a*q**d)
        for j,k in product(range(1,a+1),range(1,d+1)):
            b,c=p**j,q**k
            if b+c>E or b*c<=E:continue
            H=[C*p**(j-1)*q**(k-1),C*p**(a-j)*q**(k-1),C*p**(j-1)*q**(d-k)]
            D=list(map(ds,H));T=[E,E//b,E//c]
            R=[reach(Di,t) for Di,t in zip(D,T)]
            if any(R[0]>>(E-v*b)&1 for v in range(T[1]+1) if R[1]>>v&1):continue
            if any(R[0]>>(E-v*c)&1 for v in range(T[2]+1) if R[2]>>v&1):continue
            tested+=1
            windows=[sorted(chunks(s),key=lambda t:t[0]) for s in R]
            for ((z,Z),(u,U),(v,V)) in product(*windows):
                L=Z-z
                if L==0 or min(b,c)<=L+1:continue
                left=E-z-b*u-c*v
                if left<0:continue
                w=rectangle(left,L,b,c,U-u,V-v)
                if w is None:continue
                x,y,t=w
                coeffs=[z+x,u+y,v+t]
                if coeffs[1] in D[1] and coeffs[2] in D[2]:continue
                rep=[witness(x,Dj) for x,Dj in zip(coeffs,D)]
                print('N',N,'factorization',fac,'excess',E,'cuts',b,c,'cores',H)
                print('interval bounds',((z,Z),(u,U),(v,V)),'coefficients',coeffs)
                print('disjoint row coefficient representations',rep)
                print('all maximal predecessor deficiencies',[2*(N//p)-sig[(N//p)//2] for p,_ in fac],
                  'positive instances tested before this',tested)
                raise SystemExit(0)
print('none found in this test scope',tested)
