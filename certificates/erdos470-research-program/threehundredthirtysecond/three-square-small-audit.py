from math import isqrt,prod
from pathlib import Path
B=20000
def prime(p):
    return p>=2 and all(p%i for i in range(2,isqrt(p)+1))
def fs(n):
    res=[];m=n
    for q in range(2,isqrt(n)+1):
        if q*q>m:break
        while m%q==0:res.append(q);m//=q
    if m>1:res.append(m)
    assert prod(res)==n and all(prime(q) for q in res)
    return [q for q in res if q!=3]
a=[];b=[]
count=0
for p in range(7,B+1):
    if not prime(p) or p%12 not in (1,11):continue
    fac=fs(p*p+p+1)
    assert all(q%12 in (1,7) for q in fac)
    if p%12==11:count+=1
    if all(q%12==1 for q in fac):
        (a if p%12==1 else b).append(p)
s=10**15
normal=sum((s*(p+1)+p*p-1)//(p*p) for p in b)
normal13=sum((s*(p+1)+p*p-1)//(p*p) for p in b if p%13 not in (3,9))
assert a[:2]==[13,61] and b[0]==47
print('independent trial factor sample',B,'normal input',count,'normal allowed',len(b),'exceptional allowed',len(a))
print('exact log upper',normal+(s*14+168)//169,'q13',normal13+(s*14+168)//169,'q>=61',normal+(s*62+3720)//3721)
x=13*47
d=3*x*x-2*183*2257; S=2*183*2257;dis=S*S+4*d*(S-3)
r=isqrt(dis)
assert r*r<dis<(r+1)**2
M=37*61**2
res=[k for k in range(M) if (x*x*k*k+1)%M==0]
assert res==[28354,34903,102774,109323]
print('prime 13/47 prefix, discriminant',dis,'sqrt floor',r,'CRT modulus',M,'residues',res)
