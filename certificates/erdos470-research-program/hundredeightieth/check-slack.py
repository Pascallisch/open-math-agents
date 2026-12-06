"""Exact direct cross-check of the new bounded-slack first crossing test."""
from math import isqrt
from collections import Counter
F=23
limit=50000
SL_CAP=512
div=[[] for _ in range(limit+1)]
for d in range(1,limit//3+1,2):
    for H in range(3*d,limit+1,2*d):
        div[H].append(d)
pr=bytearray([1])*(2*limit+1);pr[:2]=bytes(2)
for p in range(2,isqrt(2*limit)+1):
    if pr[p]:
        pr[p*p::p]=bytes(len(pr[p*p::p]))
out=Counter()
controls=[]
for H in range(3,limit+1,2):
    proper=div[H];s=sum(proper);S=H+s;d=H-s
    if d<=0 or s<2*F:continue
    delta=1;u=0
    for x in proper:
        delta=max(delta,x-u);u+=x
    w=s-2*F+1
    SL=min(SL_CAP,H+F-1)
    if delta*(2*H-1)>d*(w+SL):continue
    P=1
    for x in proper:P|=P<<x
    mask=(1<<w)-1
    if ((P>>F)&mask)!=mask:continue
    out['cores']+=1
    out['extra cores']+=delta*(2*H-1)>d*w
    G=[g for g in range(1,F) if not (P>>g)&1]
    for q in range(3,(2*H-1)//d+1,2):
        if not pr[q] or H%q==0:continue
        out['crossings']+=1
        power=q;e=1
        while (2*H-d*q)*power<S:
            power*=q;e+=1
        E=((2*H-d*q)*power-S)//(q-1)
        assert 0<=E<S and E%q==S%q
        if E==0:
            out['perfect crossings']+=1;continue
        Slack=max(0,q*delta-w)
        assert Slack<=SL
        theta=1+(H+F-1)%q
        high_eligible=theta<=Slack
        extra=theta<=SL
        selector=(q==3 or any((S-g)%q==0 for g in G) or extra)
        D=1; trunc=(1<<(E+1))-1
        u=1
        for a in range(e+1):
            for x in proper+[H]:
                if x*u<=E:
                    D=(D|(D<<(x*u)))&trunc
            u*=q
        represented=(D>>E)&1
        assert represented or selector
        if E>=F and q>=5 and not high_eligible:
            assert represented
            if Slack>0:
                out['slack crossings covered by residue']+=1
                if len(controls)<4:controls.append((H,q,e,E,Slack))
        if not represented:out['weird']+=1
        if selector:out['candidates evaluated']+=1
print(sorted(out.items()))
print('nonempty-slack actual high-band controls:',controls)
assert out['weird']==0 and out['extra cores']>0

# A literal control with some actual holes and positive E>=F on the extra margin.
H,q,F=105,11,34
ds=div[H];s=sum(ds);S=H+s
P=1
for v in ds:P|=P<<v
L=[x for x in range(s+1) if (P>>x)&1]
Delta=max(v-u for u,v in zip(L,L[1:]))
w=s-2*F+1
R=0
for u in L:R|=(((1<<w)-1)<<F)<<(q*u)
E=-(H-s)
e=0
while E<0:
    E=q*E+S;e+=1
assert e==2
holes=[x for x in range(F,S+1) if not (R>>x)&1]
assert (Delta,w,E,holes)==(2,20,126,[65,66])
assert q*Delta-w==2 and 2<1+(H+F-1)%q
assert (R>>E)&1 and E==77+11+35+3
print('literal high-band control: H=105, q=11, F=34, excess',E,'R holes',holes,'actual omission 77+11+35+3')
