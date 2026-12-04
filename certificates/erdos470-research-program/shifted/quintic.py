"""Exact fifth-power characters for the two remaining odd-prime alphabets."""
from itertools import product
from math import prod


PROBES = (11,31,41,71,151,191)
CASES = (((2,3,7,19),(11,31,41,71)),
         ((2,3,13,19),(11,31,71,151)),
         ((2,3,13,19),(11,31,71,191)))


def char(x, p):
    if p == 25:
        root = 6
        power = 4
    else:
        power = (p-1)//5
        root = next(pow(a,power,p) for a in range(2,p) if pow(a,power,p)!=1)
    v=pow(x,power,p)
    assert pow(root,5,p)==1 and root!=1
    return next(i for i in range(5) if pow(root,i,p)==v)


def gauss(rows):
    a=[list(r) for r in rows]
    pivot=0
    for j in range(len(a[0])):
        k=next((i for i in range(pivot,len(a)) if a[i][j]%5),None)
        if k is None:continue
        a[k],a[pivot]=a[pivot],a[k]
        a[pivot]=[x*pow(a[pivot][j],-1,5)%5 for x in a[pivot]]
        for i in range(len(a)):
            if i!=pivot:
                a[i]=[(x-a[i][j]*y)%5 for x,y in zip(a[i],a[pivot])]
        pivot+=1
    return a,pivot


def compute():
    forms=[]
    for qs,ps in CASES:
        A=[[char(q,p) for q in qs] for p in ps]
        assert gauss(A)[1]==4
        h=[char(q,25) for q in qs]
        coeffs=next(c for c in product(range(5),repeat=4)
                    if all(sum(c[i]*A[i][j] for i in range(4))%5==h[j] for j in range(4)))
        form=[1]+[(-coeffs[ps.index(p)])%5 if p in ps else 0 for p in PROBES]
        print('bases',qs,'probes',ps,'rows',A,'obstruction',form)
        forms.append(form)
    rank=gauss(forms)[1]
    active=tuple(p for j,p in enumerate(PROBES,1) if any(row[j] for row in forms))
    assert active==(11,31,71,151,191) and rank==3
    print('combined rank',rank,'kernel fraction among units 1/',5**rank,
          'modulus',25*prod(active))
    reduced=[row[:3]+row[4:] for row in forms]
    assert sum(all(sum(x*y for x,y in zip(v,row))%5==0 for row in reduced)
               for v in product(range(5),repeat=6))==125
    return forms,rank


if __name__=='__main__':
    compute()
