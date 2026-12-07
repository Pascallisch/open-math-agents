"""Reproduce the mixed-exponent reductions, example factors and gap boxes."""
from fractions import Fraction as F
from itertools import product
from math import prod,isqrt

def s(p,e):
    return (p**(e+1)-1)//(p-1)

def blocksmod(p,h,v):
    j=(h+1)%v or v
    return [(h,s(p,h)%v)]+[(h+(v-1)*k,s(p,h+(v-1)*k)%v) for k in (j,j+v)]

local=0
multi=0
for v in (3,5,7,11,13,17,19,23,29,31):
    for p in range(2,61):
        for h in range(7):
            for e,w in blocksmod(p,h,v):
                assert e>=h and (e-h)%(v-1)==0 and (e==h or (e+1)%v==0)
                assert w in (0,s(p,h)%v)
                if p!=v and p%v: assert pow(p,e,v)==pow(p,h,v)
                local+=1
    for ph in (((v,0),(67,2),(73,1)),((v,4),(61,1),(71,0)),((67,0),(73,1),(61,4))):
        H=prod(pow(p,h,v) for p,h in ph)%v
        SH=prod(s(p,h)%v for p,h in ph)%v
        for rows in product(*(blocksmod(p,h,v) for p,h in ph)):
            Q=prod(pow(p,e,v) for (p,_),(e,w) in zip(ph,rows))%v
            SQ=prod(w for e,w in rows)%v
            assert Q in (0,H) and SQ in (0,SH)
            if any(p==v and h==0 and e>0 for (p,h),(e,w) in zip(ph,rows)):
                assert Q==0 and H!=0
            else:
                assert Q==H
            multi+=1
print('local modular controls:',local,'mixed product controls:',multi)

H=317**4*1171
SH=s(317,4)*s(1171,1)
numbers=[105*H+157,105*H+157-104*SH,157,104*SH-157]
factors=[[(2,3),(155200550015339,1)],[(2,3),(3,1),(1029767,1),(278363,1)],
         [(157,1)],[(3,2),(47,1),(2918971213637,1)]]
for n,fs in zip(numbers,factors):
    assert n==prod(p**e for p,e in fs)
    for p,e in fs:
        assert p==2 or p>2 and p%2 and all(p%d for d in range(3,isqrt(p)+1,2))
    print(n,fs)

def gap(bases,mn):
    L=F(105,104)
    for M in range(max(mn),12):
        families=[]
        for p,m in zip(bases,mn):
            known=[(F(s(p,e),p**e),)*2 for e in range(m,M) if s(p,e)%3]
            families.append(known+[(F(s(p,M),p**M),F(p,p-1))])
        ds=[]
        for pp in product(*families):
            lo=prod(x for x,_ in pp)
            hi=prod(y for _,y in pp)
            if lo<=L<=hi: break
            ds.append(min(abs(L-lo),abs(L-hi)))
        else:
            return M,min(ds)
    raise AssertionError('control not separated')
for P,m in (((317,1171),(4,1)),((317,631,947,953,967,971,1531),(4,1,2,1,2,1,1))):
    M,d=gap(P,m)
    for exps in product(*(range(lo,lo+4) for lo in m)):
        ss=[s(p,e) for p,e in zip(P,exps)]
        if all(x%3 for x in ss):
            I=F(prod(ss),prod(p**e for p,e in zip(P,exps)))
            assert abs(I-F(105,104))>=d>0
    print('gap control:',P,'M=',M,'delta=',d)
