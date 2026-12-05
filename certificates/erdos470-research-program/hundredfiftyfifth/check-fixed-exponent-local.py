"""Small exact dominance tests. No untested modular filter is an exclusion."""
from collections import defaultdict
from math import gcd,lcm
from functools import cache
A=8633
B=8064
M=2*B
KS=tuple(range(16,A,24))

def rg(r,n,l):
    if n==0: return 1,0
    e,s=rg(r,n//2,l)
    h=s*(1+e)%l
    q=e*e%l
    return (q*r%l,(h+q)%l) if n%2 else (q,h)
def chi(x,p):
    v=pow(x%p,(p-1)//2,p)
    return -1 if v==p-1 else v
def divide(a,b):
    a=list(a)
    q=[0]*(len(a)-len(b)+1)
    assert b[-1]==1 and q
    for i in reversed(range(len(q))):
        q[i]=a[i+len(b)-1]
        for j in range(len(b)):
            a[i+j]-=q[i]*b[j]
    assert not any(a)
    return tuple(q)
@cache
def cyclo(n):
    ans=(-1,)+(0,)*(n-1)+(1,)
    for d in range(1,n):
        if n%d==0:
            ans=divide(ans,cyclo(d))
    return ans
def ev(f,r,p):
    out=0
    for c in reversed(f):
        out=(r*out+c)%p
    return out
sq={A*z*z%M for z in range(M) if gcd(z,M)==1}
rs=[r for r in range(17,M,24) if gcd(r,M)==1]
def run(a):
    polys=[cyclo(w) for w in range(2,a+2) if (a+1)%w==0]
    table={}
    for p in (89,97):
        d=defaultdict(set)
        for r in range(1,p):
            s=tuple(chi(ev(f,r,p),p) for f in polys)
            _,R=rg(r,a+1,p)
            if R and 0 not in s:
                d[-r*pow(R,-1,p)%p].add(s)
        table[p]=d
    numer=[k for k in KS if table[89][k%89]&table[97][k%97]]
    low=set()
    for r in rs:
        ra,R=rg(r,a,M)
        R=(R+ra)%M
        k=(B+1-r)*pow(ra,-1,M)%M
        if k in KS and (r+k*R)%M in sq:
            low.add(k)
    paired=[k for k in numer if k in low]
    mod5=[k for k in paired if any((r+k*rg(r,a+1,5)[1])%5 in (2,3) for r in (1,2,3,4))]
    return len(set().union(*table[89].values()) & set().union(*table[97].values())), paired,mod5

if __name__=='__main__':
    T=lcm(*(p**e*(p-1) for p,e in ((2,8),(3,2),(5,1),(7,1),(89,1),(97,1))))
    assert T==7657816320
    hits={}
    for a in range(3,100,2):
        signs,b,c=run(a)
        if signs and not c and T%(a+1)==0:
            print(a,'patterns before quotient cut',signs,'remaining before mod5',b)
            hits[a]=b
    assert hits[5]==[2464,6064,8584]
    assert 23 in hits and 29 in hits
    print('precursor dominance barred on these exponent classes mod',T,tuple(hits))
