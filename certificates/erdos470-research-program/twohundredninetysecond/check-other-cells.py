"""Compare unrestricted and single-odd dyadic cell tests to literal arithmetic."""
from random import Random
from math import prod
rng=Random(292)
def sigma(q,e,m):
    if q==1:return (e+1)%m
    return ((pow(q,e+1,(q-1)*m)-1)//(q-1))%m
def val(x):
    if not x:return 10000
    return (x&-x).bit_length()-1
n=0
M=2**8
for _ in range(620):
    m=rng.randrange(3,9)
    es=rng.choices(range(1,46,2),k=m)+rng.choices((2,4,6,8,12,16),k=rng.randrange(5))
    qs=[rng.randrange(1,M,2) for _ in es[1:]]
    U=prod(pow(q,e,M) for q,e in zip(qs,es[1:]))%M
    S=prod(sigma(q,e,M) for q,e in zip(qs,es[1:]))%M
    for a in (1,3,5,7):
        res=[(2*(pow(x,es[0],M)*U+1)-S*sigma(x,es[0],M))%M for x in range(a,M,8)]
        assert (0 in res)==(a*U%8==7)
        n+=1
print(f'{n} frozen-input many-odd modulo-eight cells checked directly')
g0=g1=0
M=2**10
for _ in range(270):
    a=rng.choice([j for j in range(1,100,2) if val(j+1)!=2])
    h=val(a+1)
    es=rng.choices((2,4,6,8,12,16),k=rng.randrange(5))
    qs=rng.choices((3,5,7,9,11,17,19,25),k=len(es))
    U=prod(q**e for q,e in zip(qs,es))
    S=prod((q**(e+1)-1)//(q-1) for q,e in zip(qs,es))
    z=(h!=1)
    mod=M<<z
    roots=[x for x in range(1,M,2) if (2*(pow(x,a,mod)*U+1)-S*sigma(x,a,mod))%mod==0]
    assert len(roots)==1 and roots[0]%8==7,(a,roots)
    depth=val(U-1)+int(h==1)
    assert min(val(roots[0]+1),10)==min(depth,10)
    A=depth+h-1
    assert min(val(S*sigma(roots[0],a,M)),10)==min(A,10)
    if z:g1+=1
    else:g0+=1
print(f'{g0} unit-slope and {g1} scaled-slope sole-odd roots with verified input and output depths')
