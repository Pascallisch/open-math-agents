from itertools import product
from math import prod

def sigma(f):
    return prod(sum(p**k for k in range(a+1)) for p,a in f.items())

def check(h,p,q,g,f,terms):
    n=h*p*q
    assert prod(r**a for r,a in f.items())==h
    fac=f | {p:1,q:1}
    E=sigma(fac)-2*n
    assert E>0 and all(sigma(fac | {r:a-1})<2*n//r for r,a in fac.items())
    divs={prod(r**k for r,k in zip(f,ks)) for ks in product(*(range(a+1) for a in f.values()))}-{h}
    s=sum(divs)
    b=1
    for d in sorted(divs):
        b |= b<<d
    assert all((b>>m)&1 for m in range(g,s-g+1))
    assert g*p<=s-2*g+1 and g*q<=(p+1)*s-2*g+1 and E>=g
    allowed={h,p*h}|{d*w for d in divs for w in (1,p,q)}
    assert len(allowed)==2+3*len(divs)
    assert len(set(terms))==len(terms) and all(d in allowed and n%d==0 and d<n for d in terms)
    assert sum(terms)==E
    print(n,E,h,p,q,g,s,len(terms))

check(825,13,17,23,{3:1,5:2,11:1},[825]+[17*d for d in (1,5,75,165,275)]+[1,15,25,33,55,75,165,275])
check(675,13,29,23,{3:3,5:2},[13*d for d in (1,9,25,27,45,75,135,225)]+[29*d for d in (25,135)]+[1,3,25,135])
