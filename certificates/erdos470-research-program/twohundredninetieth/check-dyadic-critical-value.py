"""Independent ring evaluation of the two-coordinate image and critical residue."""
from math import prod
from random import Random
from itertools import product

def block(q,e,mod):
    if q==1:return (e+1)%mod
    return (pow(q,e+1,(q-1)*mod)-1)//(q-1)%mod

def setup(es,signs,z):
    j=next(j for j,e in enumerate(es) if j and e%4==2)
    saved=z[:];saved[0]=saved[j]=0
    ysum=sum(saved[k] for k in range(1,len(es)) if es[k]%4==2)
    def F(x,y,M):
        w=saved[:];w[0]=x;w[j]=y-ysum
        mod=2**(M+5)
        powers=outs=den=1
        for e,s,t in zip(es,signs,w):
            q=s*(1+2*t)*pow(1-2*t,-1,mod)%mod
            powers=powers*pow(q,e,mod)%mod
            outs=outs*block(q,e,mod)%mod
            den=den*pow(1-2*t,e,mod)%mod
        R=(2*(powers+1)-outs)*den%mod
        assert R%32==0
        return R//32
    return F,saved,j,ysum
def grad(F,x,y,k):
    t=2**k;A=F(x,y,2*k)
    return ((F(x+t,y,2*k)-A)//t%t,(F(x,y+t,2*k)-A)//t%t)
def critical(F,M):
    x=y=0;assert grad(F,x,y,1)==(0,0)
    for k in range(1,M):
        h=2**k
        hits=[(u,v) for u,v in product((x,x+h),(y,y+h)) if grad(F,u,v,k+1)==(0,0)]
        assert len(hits)==1
        x,y=hits[0]
    return x,y
rng=Random(290)
families=obstructions=flexible=0
for i in range(170):
    if i<10:
        es=[3,2,26]+[32]*i
        sg=[1,1,1]+rng.choices((-1,1),k=i)
    else:
        es=[rng.choice(range(3,148,8)),rng.choice([2,6,10,14,18,22,26])]+rng.choices([2,4,6,8,10,12,16,18,24,32],k=rng.randrange(6))
        sg=[1]+rng.choices((-1,1),k=len(es)-1)
    C=(es[0]+1)//4*prod(e+1 for e,s in zip(es[1:],sg[1:]) if s==1)
    if C%8!=1:continue
    d=(1-C)//8
    J=[k for k in range(1,len(es)) if es[k]%4==2]
    rigid=all(e%8!=4 for e in es[1:]) and len({es[j]%8 for j in J})==1
    M=4
    his=set()
    zz=[rng.choices(range(8),k=len(es)) for _ in range(3)]
    if not rigid:
        a=next((i for i,e in enumerate(es) if i and e%8==4),None)
        alt=[0]*len(es)
        if a is not None:alt[a]=1
        else:
            alt[next(i for i in J if es[i]%8==2)]=1
            alt[next(i for i in J if es[i]%8==6)]=-1
        zz.append(alt)
    zz.append([0]*len(es))
    for z in zz:
        F,ws,j,ysum=setup(es,sg,z)
        x,y=critical(F,M)
        D=F(x,y,M)
        ws[j]=-ysum
        assert D%4==(d-sum((e//2)*(e//2+1)*w*w for e,w in zip(es[1:],ws[1:])))%4
        his.add(D%4)
        actual={F(u,v,M) for u,v in product(range(2**M),repeat=2)}
        expected={D%2**M}
        for m in range((M+1)//2):
            expected.update((D+(q<<2*m))%2**M for q in range(1,2**(M-2*m),2))
        assert actual==expected
        if C%32==17 and rigid:
            assert D%4==2 and 0 not in actual
            obstructions+=1
        families+=1
    if not rigid:assert his=={d%4,(d+2)%4};flexible+=1
assert families>=100 and obstructions>=30 and flexible>=5
print(f'{families} fixed-radical complete ring images, {obstructions} uniform depth-three exclusions, {flexible} profiles with both critical residues modulo 4')
