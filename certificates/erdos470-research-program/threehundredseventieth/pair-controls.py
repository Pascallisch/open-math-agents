"""Literal above-core interval and central gap checks for separated pairs."""
from math import isqrt,prod

def prime(n):
    return n>1 and all(n%j for j in range(2,isqrt(n)+1))

def has(bits,e):return (bits>>e)&1

def lit(A,p,q,beta_num,beta_den):
    old=[j for j in range(1,A+1) if A%j==0]
    T=sum(old[:-1]);M=A+T;D=A-T
    assert prime(p) and prime(q) and p>=A-2
    assert 2*beta_num*p <= beta_den*(3*A-2*D-8)
    assert D+4<q-p<=T-5 and q>=3*p-M+2
    bits=1
    for c in old:bits|=bits<<c
    for e in range(6,M+1,6):
        assert has(bits,e)==(not T<e<A)
    with_three=bits
    for c in p,q,3*p:with_three|=with_three<<c
    cases=[0,0,0]
    for e in range(M+6,4*p,6):
        assert has(with_three,e)
        cases[0 if e<=p+M else 1 if e<3*p else 2]+=1
    return M,D,cases

A=35595
p=next(p for p in range(A-2,A+200,2) if prime(p))
q=next(q for q in range(p+20,p+300,2) if q-p>58 and prime(q))
for A,p,q,beta_num,beta_den in ((315,401,587,1,1),(315,331,373,4,3),
                                 (1365,1367,1427,4,3),(A,p,q,4,3)):
    M,D,cases=lit(A,p,q,beta_num,beta_den)
    print(A,'D',D,'pair',p,q,'above-core multiple counts',cases)
    if A==315:
        left=150001 if beta_num==1 else 130001
        end=(beta_num*p*p-1)//beta_den
        far=[ell for ell in range(left,end+1,2) if prime(ell)]
        n=A*p*q
        sig=M*(p+1)*(q+1)
        for i,ell in enumerate(far,1):
            n*=ell;sig*=ell+1
            if sig>2*n:break
        else:raise RuntimeError('no abundant prefix')
        assert sig//(ell+1)<2*(n//ell)
        print('  exact abundant prefix','fresh bases',i+2,'last',ell,'semiperfect by closure')
