"""Integer controls for unit solutions, their CRT tuning and neutral padding.
These do not enumerate the asymptotic dense shell.
"""
from math import gcd,isqrt,prod

def ps(p,e): return (p**(e+1)-1)//(p-1)
def prime(p):
    return p==2 or p>2 and p%2 and all(p%d for d in range(3,isqrt(p)+1,2))
def after(base,target,m,exclude=()):
    p=target+max(0,(base-target)//m)*m
    while p<=base or p in exclude or not prime(p): p+=m
    return p
H=317**4*1171; S=ps(317,4)*ps(1171,1)
A=104*S; B=105*H
assert gcd(H,S)==gcd(S,105*157)==gcd(B,157)==1
assert S==4*11*293*311*2961121
assert (A-157)*pow(B,-1,8)%8==1
special=(11,13,293,311,2961121)
for p in special:
    assert prime(p) and pow((-157*pow(B,-1,p))%p,(p-1)//2,p)==1
print('old odd output/coefficient prime unit signs:',special)

def unit_pair(p,k):
    m=p**k
    if A%p:
        x=next(x for x in range(1,p) if (B*x*x+157)%p)
        y=(B*x*x+157)*pow(A,-1,m)%m
    else:
        y=1; u=(A-157)*pow(B,-1,m)%m
        if p==2:
            x=1
            for j in range(3,k):
                if (u-x*x)%2**(j+1): x+=2**(j-1)
        else:
            x=next(x for x in range(1,p) if (x*x-u)%p==0)
            step=p
            for _ in range(1,k):
                x+=((u-x*x)//step*pow(2*x,-1,p)%p)*step
                step*=p
    assert gcd(x*y,m)==1 and (A*y-B*x*x-157)%m==0
    return x,y

def crt(rows):
    m=prod(q for q,a in rows)
    v=sum(a*(m//q)*pow(m//q,-1,q) for q,a in rows)%m
    return v,m

def smod(q,n,m):
    # repeated concatenate geometric-sum blocks; return sum of n terms
    u,s=1,0
    a,t=q%m,1
    while n:
        if n&1:
            u,s=u*a%m,(s+u*t)%m
        a,t=a*a%m,(t+a*t)%m
        n>>=1
    return s

checks=0
pset=tuple(sorted(set([p for p in range(2,201) if prime(p)]+list(special)+[317,1171])))
for p in pset:
    for k in (1,2,3,8,13): unit_pair(p,k);checks+=1
print('prime-power tests:',checks)
for data in ([(2,5),(3,1)], [(2,9),(3,7),(5,3),(11,5),(13,4),(293,3),(311,3),(317,2),(1171,2),(2961121,2)]):
    z=[(p,k,unit_pair(p,k)) for p,k in data]
    x,M=crt([(p**k,xy[0]) for p,k,xy in z])
    y,_=crt([(p**k,xy[1]) for p,k,xy in z])
    phi=prod((p-1)*p**(k-1) for p,k,xy in z)
    T=M*phi
    b1=pow(x,-1,M);b2=1
    n1=T-1;n2=(-y*pow(x,-1,M))%M
    for q1,l1,q2,l2 in [(b1,n1,b2,n2),(b1+M,n1+T,b2+2*M,n2+T)]:
        assert pow(q1,l1-1,M)*pow(q2,l2-1,M)%M==x*x%M
        assert smod(q1,l1,M)*smod(q2,l2,M)%M==y
        assert smod(q2,T+1,M)==pow(q2,T,M)==1
    print('CRT product modulus bits:',M.bit_length(),'two residue replays: passed')
    if M==96:
        q1=after(2000,b1,M);q2=after(q1,1,M)
        d1=after(q2,T-1,T);d2=after(q2,n2,M,(d1,))
        dr=after(q2,1,M,(d1,d2))
        pad_r,mm=crt([(M,1),(dr,dr-1)])
        q3=after(max(q2,dr),pad_r,mm)
        assert (A*smod(q1,d1,M)*smod(q2,d2,M)*smod(q3,dr,M)-
                B*pow(q1,d1-1,M)*pow(q2,d2-1,M)*pow(q3,dr-1,M)-157)%M==0
        for q in (317,1171,q1,q2,q3):
            blocks=[(317,5),(1171,2),(q1,d1),(q2,d2),(q3,dr)]
            assert all(smod(p,e1,q) for p,e1 in blocks)
        for l in pset:
            if l<=157:
                assert all(smod(p,e1,l) for p,e1 in ((q1,d1),(q2,d2),(q3,dr)))
        print('literal prime blocks (base, successor):',[(q1,d1),(q2,d2),(q3,dr)])
