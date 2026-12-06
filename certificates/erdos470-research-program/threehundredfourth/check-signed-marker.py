"""Literal finite event replays, independent of the exchange proof."""
from fractions import Fraction
from functools import lru_cache
from itertools import product
from math import prod


@lru_cache(None)
def maximize(u, left, active):
    if not left and not active:
        return u
    vals=[]
    if left:
        for x in range(u+1):
            vals.append(maximize(u+x,left-1,tuple(sorted((*active,x)))))
    for i,x in enumerate(active):
        vals.append(maximize(2*(u-x),left,active[:i]+active[i+1:]))
    return max(vals)


def factors(n):
    out=[]
    p=3
    while p*p<=n:
        a=0
        while n%p==0:
            a+=1
            n//=p
        if a:out.append((p,a))
        p+=2
    if n>1:out.append((n,1))
    return out


def pindex(p,a):
    return Fraction(p**(a+1)-1,(p-1)*p**a)


def integer_events():
    count=markers=0
    for N in range(3,6001,2):
        f=factors(N)
        actual=prod(pindex(p,a) for p,a in f)
        delta=actual*N-2*N
        assert delta.denominator==1
        if not delta or abs(delta)>=N:
            continue
        for mask in product((0,1),repeat=len(f)):
            chosen=[t for m,t in zip(mask,f) if m]
            fixed=[t for m,t in zip(mask,f) if not m]
            k=len(chosen)
            if not k:continue
            A=prod(p**a for p,a in fixed)
            D=A
            idx=prod(pindex(p,a) for p,a in fixed)
            Y=Fraction(N,abs(delta))
            B=12*k+1
            ev=sorted([(p,0,p,a) for p,a in chosen]+
                      [(p**(a+1),1,p,a) for p,a in chosen]+[(Y,-1,0,0)])
            for X,kind,p,a in ev:
                assert idx!=2
                assert abs(idx-2)*D>=1 and X<=B*D
                count+=1
                if kind==-1:
                    assert Y<= (B*A)**(4**k-k*2**k)
                    markers+=1
                    break
                if kind==0:
                    D*=p-1
                    idx*=Fraction(p,p-1)
                else:
                    assert D%(p-1)==0
                    D=D//(p-1)*p**a
                    idx*=1-Fraction(1,p**(a+1))
    return count,markers


if __name__=='__main__':
    for k in range(1,5):
        ans=maximize(1,k,())
        assert ans==4**k-k*2**k
        print(f'k={k}: exhaustive integer event relaxation maximum {ans}')
    n,m=integer_events()
    print(f'{n} actual rational prefix or marker checks across {m} unitary decompositions')
