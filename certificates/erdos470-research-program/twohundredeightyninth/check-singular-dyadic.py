"""Exact arithmetic tests for the Cayley and negative normalization arguments."""
from math import comb,prod
from random import Random

def Q(es,sg,ws):
    z=[2*x for x in ws]
    L=(prod((1+x)**e for x,e in zip(z,es))+prod((1-x)**e for x,e in zip(z,es)))//2
    B=[]
    for e,s,x in zip(es,sg,z):
        l=e+1;odd=int(s==1);D=1
        if e%2:
            assert s==1
            D=2 if e%4==1 else 4
        n=sum(comb(l,j)*x**(j-odd) for j in range(odd,l+1,2))
        assert n%D==0
        B.append(n//D)
    return L-prod(B)
def P(q,e):return ((q**(e+1)-1)//(q-1)) if q!=1 else e+1
def dyad(a):
    return 2 if a%4==1 else 4
def v(z):return 200 if z==0 else (abs(z)&-abs(z)).bit_length()-1
rng=Random(289)
I=II=liftI=liftII=neg=reject=0
def retain(es,sg,ws,j,scale):
    assert (Q(es,sg,ws)//scale)%2==0
    for power in range(1,12):
        assert Q(es,sg,ws)%(scale*2**power)==0
        y=ws[:];y[j]+=2**power
        possibilities=[z for z in (ws,y) if Q(es,sg,z)%(scale*2**(power+1))==0]
        assert len(possibilities)==1
        ws=possibilities[0]
    return ws
for how in (1,2):
    for _ in range(620):
        odds=rng.choices([1,5,9,13,17,21],k=2) if how==2 else [rng.choice((3,11,19,27,35,43,51,59))]
        ev=rng.choices([2,4,6,8,10,12,14,16,24],k=rng.randrange(6))
        es=odds+ev;sg=[1]*how+rng.choices((-1,1),k=len(ev))
        C=prod((e+1)//dyad(e) if e%2 else (e+1 if s==1 else 1) for e,s in zip(es,sg))
        ws=rng.choices(range(8),k=len(es))
        z=[2*x for x in ws]
        mod=2**12
        qs=[s*(1+x)*pow(1-x,-1,mod)%mod for s,x in zip(sg,z)]
        E=2*(1+prod(q**e for q,e in zip(qs,es)))-prod(P(q,e) for q,e in zip(qs,es))
        assert (4*Q(es,sg,ws)-E*prod((1-x)**e for x,e in zip(z,es)))%mod==0
        if how==2:
            assert Q(es,sg,ws)%8==(1-C+4*ws[0]*ws[1])%8
            I+=1
            if C%4==1:
                ws[0]=1;ws[1]=(1-C)//4%2
                y=retain(es,sg,ws,1,4)
                assert Q(es,sg,y)%(4*2**12)==0
                liftI+=1
        else:
            J=[i for i,e in enumerate(es) if e%4==2]
            assert Q(es,sg,ws)%8==(1-C)%8
            if C%8==1:
                assert (Q(es,sg,ws)//8)%2==((1-C)//8+ws[0]**2+sum(ws[i]**2 for i in J)+ws[0]*sum(ws[i] for i in J))%2
            if C%16==9 and J:
                ws=[1]+[0]*len(ev)
                y=retain(es,sg,ws,J[0],8)
                assert Q(es,sg,y)%(8*2**12)==0
                liftII+=1
            II+=1
for _ in range(1250):
    a=rng.choice(range(1,96,2))
    q=rng.choice([3,7,11,19,23,31,47,59,63,127])
    f=v(P(q,a))
    if f<3:continue
    bs=rng.choices([5,13,17,29,41],k=rng.randrange(4))
    es=[2**rng.randrange(max(1,f-2),max(1,f-2)+2) for _ in bs]
    b=min(map(v,es),default=200)
    U=prod(x**e for x,e in zip(bs,es))
    D=P(q,a)*prod(P(x,e) for x,e in zip(bs,es))
    N=q**a*U
    assert min(v(N+1),f)==min(v(q+1),f)
    if v(a+1)!=2:
        assert v(2*(N+1)-D)<=f
        reject+=1
    else:
        k=min(f-1,b+3-f)
        assert (D//(2*(q+1)))%2**k==((a+1)//4)%2**k
        # Divide the residue by the dyadic part and invert the odd part.
        den=q+1
        y=((N+1)>>v(den))*pow(den>>v(den),-1,2**k)%2**k
        assert (N+1)%2**v(den)==0 and y==a%2**k
        if (3*a-1)%2**(k+2):
            assert (2*(N+1)-D)%2**(f+k)
            reject+=1
    neg+=1
print(f'{I+II} exact transforms: {I} two-odd profiles, {II} one-positive; {liftI}+{liftII} constructed lifts through 12 normalized bits')
print(f'{neg} negative-odd normalization tests, including {reject} explicit rejected congruences')
