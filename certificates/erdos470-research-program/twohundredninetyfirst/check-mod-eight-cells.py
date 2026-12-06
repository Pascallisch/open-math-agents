"""Compare the exact cell test with independent direct finite-ring products."""
from math import prod
from random import Random
from itertools import product

def block(q,e,m):
    if q==1:return (e+1)%m
    return ((pow(q,e+1,(q-1)*m)-1)//(q-1))%m
rng=Random(291)
cases=roots=even=0
# A direct inverse-coordinate evaluation of D*(2(N+1)-sigma)=16F.
# Modulus 2^8 is well beyond the required finite decision depth.
M=2**8
for i in range(205):
    es=rng.choices(range(1,30,4),k=2)+rng.choices((2,4,6,8,10,12,16,18),k=rng.randrange(6))
    ss=[1,1]+rng.choices((-1,1),k=len(es)-2)
    ws=[0,0]+rng.choices(range(16),k=len(es)-2)
    C=(es[0]+1)*(es[1]+1)//4*prod(e+1 for e,s in zip(es[2:],ss[2:]) if s==1)
    even_p=even_s=1
    for e,s,w in zip(es[2:],ss[2:],ws[2:]):
        q=s*(1+2*w)*pow(1-2*w,-1,M)%M
        even_p=even_p*pow(q,e,M)%M
        even_s=even_s*block(q,e,M)%M
    for u,v in product(range(2),repeat=2):
        if C%4!=1:
            expected=False
        elif u or v:
            expected=((1-C)//4+u*v)%2==0
        else:
            expected=(C-1+8*sum(w%2 for e,w in zip(es[2:],ws[2:]) if e%4==2))%16==0
        A=[];B=[]
        for e,a,Z in ((es[0],u,A),(es[1],v,B)):
            for w in range(a,64,2):
                q=(1+2*w)*pow(1-2*w,-1,M)%M
                Z.append((pow(q,e,M),block(q,e,M)))
        hit=any((2*(x*y*even_p+1)-r*s*even_s)%M==0 for x,r in A for y,s in B)
        assert hit==expected,(es,ss,ws,u,v,C,expected)
        cases+=1
        roots+=int(hit);even+=int(not u and not v)
print(f'{cases} dyadic mod-eight cells, {roots} possible, {even} even-even cells independently compared on the literal equation modulo {M}')
mixed=other=0
for _ in range(142):
    es=rng.choices(range(1,38,2),k=2)+rng.choices((2,4,6,8,10,16),k=rng.randrange(6))
    hs=[1,7]+rng.choices((1,3,5,7),k=len(es)-2)
    hs[1]=rng.choice([3,7])
    frozen=[h+8*rng.randrange(M//8) for h in hs[1:]]
    t=prod(pow(x,e,M) for x,e in zip(frozen,es[1:]))%M
    u=prod(block(x,e,M) for x,e in zip(frozen,es[1:]))%M
    for a in (1,5):
        A3=es[0]%4==es[1]%4==1 and hs[1]==3
        expected=a*hs[1]%8==(3 if A3 else 7)
        actual=any((2*(pow(q,es[0],M)*t+1)-block(q,es[0],M)*u)%M==0 for q in range(a,M,8))
        assert actual==expected
        mixed+=1
    neg=rng.choice((3,7))
    assert all((2*(pow(q,es[0],M)*t+1)-block(q,es[0],M)*u)%M!=0 for q in range(neg,M,8))
    other+=1
print(f'{mixed} mixed-sign cells and {other} double-negative obstructions independently checked with frozen other inputs')
