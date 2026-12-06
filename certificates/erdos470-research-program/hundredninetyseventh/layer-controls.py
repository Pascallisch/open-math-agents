from math import prod

def divisors(factorization):
    s = [1]
    for p,e in factorization:
        s = [d*p**j for d in s for j in range(e+1)]
    return sorted(s)

def sums(ds, limit):
    acc={0}
    for d in ds:
        if d<=limit:
            acc |= {v+d for v in acc if v+d<=limit}
    return acc

def inspect(factorization):
    n=prod(p**e for p,e in factorization)
    ds=divisors(factorization)
    E=sum(ds)-2*n
    assert E>0
    z={}
    for p,e in factorization:
        hds=[d for d in ds if d%p]
        assert E<sum(hds)<2*(n//p**e)
        L=E//p+1
        low=[d//p for d in ds if d%p==0 and d<n]
        high=sums(hds,E)
        A=sums(low,L-1)
        B={t for t in range(L) if E-p*t in high}
        z[p]=len(A)+len(B)-L,len(A&B)
    print(n,E,z)
    return z

assert inspect([(2,6),(251,1),(257,1)])=={2:(-4,0),251:(0,0),257:(0,0)}
assert inspect([(3,1),(5,1),(7,1),(11,1),(257,1)])[3]==(-11,60)
assert inspect([(3,1),(5,1),(7,1),(11,1),(211,1)])[3][0]==0
R={1,5,7,11,77,211,385}
T={35,55}
assert not R&T and all(81235%d==0 and d<81235 for d in R|T)
assert {678,679,680,681}<=sums(R,681) and 90 in sums(T,90)
