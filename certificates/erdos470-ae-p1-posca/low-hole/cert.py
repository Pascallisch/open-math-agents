# Certificate generator for the low-hole question (POSCA-04).
# Computes, for given odd A = C r^a and prime r: sigma via divisor enumeration, D, T, E,
# the exact proper-divisor subset-sum bank (big-int bitset), the full list of holes in [0,T],
# H = max hole < T/2, and for each h>1 dividing gcd(A,sigma A): whether every h-multiple in [0,T] is in the bank.
import sys, math, json
sys.path.insert(0,'.')
from bank import divisors, bank
from holes import hole_list
def is_prime(n):
    if n<2: return False
    i=2
    while i*i<=n:
        if n%i==0: return False
        i+=1
    return True
def runs(xs):
    out=[];s=p=None
    for x in xs:
        if s is None: s=p=x
        elif x==p+1: p=x
        else: out.append([s,p]); s=p=x
    if s is not None: out.append([s,p])
    return out
def analyze(A,r,a):
    ds,fac=divisors(A); sA=sum(ds); pd=ds[:-1]; T=sA-A
    ra=r**a; assert A%ra==0 and is_prime(r)
    C=A//ra; assert math.gcd(C,r)==1
    u=sum(divisors(C)[0]); D=2*A-sA; E=u-r*D
    holes=hole_list(bank(pd),T); hs=set(holes)
    low=[x for x in holes if 2*x<T]; H=max(low) if low else 0
    g=math.gcd(A,sA)
    latt={}
    for h in [h for h in divisors(g)[0] if h>1]:
        miss=[h*t for t in range(0,T//h+1) if (h*t) in hs]
        latt[h]=miss
    return dict(A=A,fac=fac,sigmaA=sA,r=r,a=a,C=C,u=u,D=D,T=T,E=E,gcd=g,
                odd=(A%2==1),deficient=(sA<2*A),holes=holes,hole_runs=runs(holes),H=H,
                E_gt_H=(E>H),E_in_bank=(E not in hs),lattice_missing={str(h):v for h,v in latt.items()})
if __name__=='__main__':
    out=[]
    for spec in sys.argv[1:]:
        A,r,a=map(int,spec.split(':'))
        c=analyze(A,r,a)
        summ={k:v for k,v in c.items() if k not in ('holes',)}
        summ['nholes']=len(c['holes'])
        print(json.dumps(summ))
        out.append(c)
    json.dump(out,open('cert_out.json','w'))
