"""Exact physical bitsets for AE-T2 count examples and every prime split."""
from sympy import divisors,divisor_sigma,factorint

def reach(n,limit,proper=False):
    r=1;mask=(1<<(limit+1))-1
    ds=divisors(n)
    for d in ds[:-1] if proper else ds:
        if d<=limit:r=(r|r<<int(d))&mask
    return r

for N,expected,W in (
    (351351,(18,7,4,3,1),(7,11)),
    (243705,(1038,347,199,148,85),(5,15,385,633)),
    (257565,(966,323,174,147,84),(11,55,231,669)),
):
    Sig=lambda n:int(divisor_sigma(n))
    E=Sig(N)-2*N; p=3; fs=factorint(N)
    assert all(2*(N//r)>Sig(N//r) for r in fs)
    assert len(W)==len(set(W)) and all(0<w<N and N%w==0 for w in W) and sum(W)==E
    m,H=N//p,N//p**int(fs[p]);L=E//p
    a=reach(m,L,True);b=reach(H,E)
    A=[t for t in range(L+1) if (a>>t)&1]
    B=[t for t in range(L+1) if (b>>(E-p*t))&1]
    C=sorted(set(A)&set(B))
    assert (E,L+1,len(A),len(B),len(C))==expected
    t=sum(w//p for w in W if w%p==0)
    assert t in C
    if N==257565:
        I=set(range(56,108))
        assert 0 not in B and (len(I&set(A)),len(I&set(B)),len(I&set(C)))==(37,35,24)
    print(dict(N=N,factors=fs,E=E,slots=L+1,A=len(A),B=len(B),overlap=len(C),witness=W,t=t))
    print('prime, slots, |A|, |B|, |intersection|, same-witness slot:')
    for r,v in fs.items():
        mr=N//r;Hr=N//r**v;Lr=E//r
        ar=reach(mr,Lr,True);br=reach(Hr,E)
        z=sum(w//r for w in W if w%r==0)
        assert (ar>>z)&1 and (br>>(E-r*z))&1
        Bs=[j for j in range(Lr+1) if (br>>(E-r*j))&1]
        print(r,Lr+1,ar.bit_count(),len(Bs),sum((ar>>j)&1 for j in Bs),z)
