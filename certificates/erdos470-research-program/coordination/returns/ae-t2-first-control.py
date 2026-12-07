"""Thing 2 independent normalized row and physical replay of AE-T2 fixture."""
from itertools import product
from math import prod
from sympy import divisors, divisor_sigma, isprime
K=3003**2
h=819
q,u,P=65951,65957,66071
pr=(q,u,P)
N=K*prod(pr)
assert all(isprime(z) for z in pr)
sigma=lambda n:int(divisor_sigma(n))
E=sigma(N)-2*N
S=sigma(K)//h
e=E//h
assert (2*K-sigma(K),sigma(K)%h,E%h)==(h,0,0)
assert prod(pr)>e # Triple row not needed in this normalized model.
vals=[2*(N//z)-sigma(N//z) for z in (3,7,11,13,*pr)]
assert all(x>0 for x in vals)
D=list(map(int,divisors(K)))
mask=1
for d in D[:-1]:mask|=mask<<d
assert all((mask>>(h*x))&1 for x in range((sigma(K)-K)//h+1))
assert S-K//h==11010
factors=q*u,q*P,u*P

def one_row(R):
    """Recover all bounded coefficient totals, use exact interval correction."""
    if not 0<=R<=S*(1+q+u+P):return
    for n in range(max(0,(R-S)//P),min(3*S,R//q)+1):
        T=R-q*n
        if T<0:continue
        for z in range(max(0,n-2*S,(T-S-6*S+119)//120),min(S,n,T//120)+1):
            lo=max(0,n-z-S,(T-120*z-S+5)//6)
            hi=min(S,n-z,(T-120*z)//6)
            if lo<=hi:
                y=lo;x=n-y-z; w=T-120*z-6*y
                assert all(0<=c<=S for c in (w,x,y,z))
                assert w+q*x+u*y+P*z==R
                return w,x,y,z

by={}
base=one_row(e)
assert base is None
for a in range(e//factors[0]+1):
 for b in range((e-a*factors[0])//factors[1]+1):
  for c in range((e-a*factors[0]-b*factors[1])//factors[2]+1):
   R=e-a*factors[0]-b*factors[1]-c*factors[2]
   w=one_row(R)
   if w is None:continue
   key=(a+b+c,sum(x>0 for x in (a,b,c)))
   by.setdefault(key,((a,b,c),w,R))
assert by
print('K h sigma(K) N E e S',K,h,sigma(K),N,E,e,S)
print('immediate-deletion deficiencies',vals)
print('successful normalized total mixed coefficients / number of mixed rows',sorted(by))
for key,W in sorted(by.items()):
 if key not in [min(by),min(by,key=lambda x:(x[1],x[0]))]:continue
 print('best',key,W)
 def recover(target):
    # A core coefficient is in the proper interval or has the whole core coin.
    if target>(sigma(K)-K)//h:
        return (K,)+recover(target-K//h)
    target*=h
    B=[1]
    for d in D[:-1]:B.append((B[-1]|B[-1]<<d)&((1<<(target+1))-1))
    assert (B[-1]>>target)&1
    w=[]
    for i in range(len(D)-2,-1,-1):
        if not (B[i]>>target)&1:
            w.append(D[i]);target-=D[i]
    assert target==0
    return tuple(w)
 mixed,ordinary,_=W
 digits=ordinary+mixed
 rows=(1,q,u,P,*factors)
 physical=[]
 for f,c in zip(rows,digits):
    W0=recover(c)
    assert sum(W0)==h*c
    physical.extend(f*d for d in W0)
    print('row',f,'normalized',c,'core digits',W0)
 assert sum(physical)==E and len(set(physical))==len(physical)
 assert all(0<d<N and not N%d for d in physical)
 print('physical terms',len(physical))
