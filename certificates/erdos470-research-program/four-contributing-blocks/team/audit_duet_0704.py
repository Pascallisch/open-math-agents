"""Alternative interval-union replay of Claude Duet's fifth personal return."""
from collections import Counter
from math import isqrt
from carry_intervals import append_digit


def isprime(p):
    return p>=2 and all(p%i for i in range(2,isqrt(p)+1))


def divisors(n):
    pairs=[d for d in range(1,isqrt(n)+1) if n%d==0]
    return sorted(set(pairs+[n//d for d in pairs]))


def intervals(n):
    ds=divisors(n)
    old=[(0,0)]
    for d in ds[:-1]:
        old=append_digit(old,d)
    return sum(ds)-n,old


def has_g(n):
    s,P=intervals(n)
    return P==[(0,1),(3,s-3),(s-1,s)] if s>=6 else all(any(a<=x<=b for a,b in P)==(x not in (2,s-2)) for x in range(s+1))


def main():
    all_inputs=set()
    def verify(name,ns):
        ns=list(ns)
        assert all(has_g(n) for n in ns)
        all_inputs.update(ns)
        print(name,len(ns),'duplicate entries',len(ns)-len(set(ns)))
    ps=[p for p in range(13,700) if isprime(p)]
    verify('first program',(1155*p**a for a,cap in ((2,240),(3,48)) for p in ps if p<cap))
    for a,cap in ((2,700),(3,150),(4,50),(5,24)):
        verify('family A exponent '+str(a),(1155*p**a for p in ps if p<cap))
    qlist=(389,397,401,409,419,433,449,467,491,521,557,601,661,733,821,953,1129)
    assert all(isprime(q) and 2304*(q+1)<2310*q for q in qlist)
    B=[]
    for q in qlist:
        for p in ps:
            if p>=80:break
            for u,v in ((1,2),(2,1),(1,3)):
                sigma=2304*((q**(u+1)-1)//(q-1))*((p**(v+1)-1)//(p-1))
                if sigma<2500000000:B.append(1155*q**u*p**v)
    verify('family B',B)
    print('distinct input count in signed programs',len(all_inputs))
    c=15015;p=16139;x=3*p-1
    assert isprime(p) and has_g(c) and p<=17241-5
    sc,pset=intervals(c*p)
    assert not any(a<=x<=b for a,b in pset) and 3<=x<=sc-3
    print('fresh prime counterexample',c,p,x,sc)
    assert has_g(15) and not has_g(45) and not has_g(75)
    count=0
    for c in range(9,202,2):
        if isprime(c):continue
        for p in range(3,44,2):
            if not isprime(p) or c%p==0 or not has_g(c*p): continue
            assert all(has_g(c*p**a) for a in (2,3,4))
            count+=1
    print('general composite-core test rows',count,'raising exponents 2,3,4')

if __name__=='__main__':
    main()
