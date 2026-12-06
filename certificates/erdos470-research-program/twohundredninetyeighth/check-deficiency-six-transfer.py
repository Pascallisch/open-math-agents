"""Exact independent check of signed conductor cells and small integer controls."""
from math import prod,gcd,lcm
from sympy import factorint,kronecker_symbol,divisors,primerange

def sf(n):return (-1 if n<0 else 1)*prod(p for p,e in factorint(abs(n)).items() if e%2)
def f(n):
    z=sf(n)
    return abs(z if z%4==1 else 4*z)
cells=exceptional=0
D=[d for d in divisors(3*5**2*7*8) if d>1]+list(range(2,29))
for K in (35,105,385,455,1155,1365):
    allowed=set(D)
    for d in allowed:
        M=lcm(2*d,f(3*K))
        us=[j for j in range(1,M,d) if gcd(j,M)==1]
        N=sum(kronecker_symbol(sf(3*K),j)!=(-1)**((j-1)//d) for j in us)
        primitive=3*K if d%2 else -3*K if d%4==2 else 6*K
        zero=d%8!=0 and d%f(primitive)==0
        assert N==0 if zero else 2*N==len(us)
        assert not zero or (d%35==0 and d%4!=0)
        if len(factorint(d))==1:assert not zero
        cells+=1;exceptional+=zero
lim=350000
sig=[0]*(lim+1)
for d in range(1,lim+1,2):
    for m in range(d,lim+1,2*d):sig[m]+=d
marks=[]
for H in range(35,lim,70):
    if sig[H]!=2*H-6:continue
    h=factorint(H)
    if h.get(5,0)%2!=1 or h.get(7,0)%2!=1:continue
    for q,a in h.items():
        if q in (5,7):continue
        U=H//q**a
        P=(q**(a+1)-1)//(q-1)
        assert (2*U-6*q)%P==0
        marks.append((H,int(q),int(a)))
        K=sf(U)
        for l in factorint(P):
            if gcd(l,6*K)==1:assert kronecker_symbol(3*K,l)==kronecker_symbol(q,l)
assert marks
print(f'{cells} exact progression cells, {exceptional} zero-cost confirmed, no prime-power exceptions')
print(f'Actual deficiency-six marked blocks in a separate divisor-sum replay: {marks}')
