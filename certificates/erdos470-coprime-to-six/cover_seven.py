"""Cover the exponent lattice by semiperfect multiples or deficient upper bounds."""
from fractions import Fraction
from functools import lru_cache
from math import isqrt,prod

@lru_cache(maxsize=None)
def power_sum(p,a):return (p**(a+1)-1)//(p-1)

def ratio(ps,upper):
    return prod(Fraction(p,p-1) if a is None else Fraction(power_sum(p,a),p**a) for p,a in zip(ps,upper))

def abundant(ps,e):return prod(power_sum(p,a) for p,a in zip(ps,e))>=2*prod(p**a for p,a in zip(ps,e))

def certificate(ps,e):
    n=prod(p**a for p,a in zip(ps,e));E=prod(power_sum(p,a) for p,a in zip(ps,e))-2*n
    if E==0:return n
    ds=[1]
    for p,a in zip(ps,e):ds=[d*p**j for d in ds for j in range(a+1)]
    ds.sort();ds.pop();ds=[d for d in ds if d<=E]
    for cap in (6000,50000,500000):
        possible={0:()};i=0;total=0
        # A parent pointer rather than a full bitset records a distinct-divisor certificate.
        while i<len(ds) and total+ds[i]<=cap:
            d=ds[i];new={t+d:(t,d) for t in possible if t+d not in possible};possible.update(new);total+=d;i+=1
        used=[];target=E
        for d in reversed(ds[i:]):
            if target in possible:break
            if d<=target:used.append(d);target-=d
        if target in possible:
            while target:target,d=possible[target];used.append(d)
            assert len(set(used))==len(used) and sum(used)==E and all(n%d==0 and d<n for d in used)
            return n
    raise ArithmeticError(('explicit certificate needed',ps,e,E))

def cover(ps):
    cores={};checked=0
    @lru_cache(maxsize=None)
    def visit(upper):
        nonlocal checked
        checked+=1
        if 0 in upper or ratio(ps,upper)<=2:return
        for v in cores:
            if all(a is None or x<=a for a,x in zip(upper,v)):break
        else:
            power=1
            while True:
                e=[power if a is None else a for a in upper]
                if abundant(ps,e):break
                power*=2
            for i in reversed(range(len(e))):
                while e[i]>0:
                    e[i]-=1
                    if not abundant(ps,e):e[i]+=1;break
            v=tuple(e);cores[v]=certificate(ps,v)
        for i in range(len(ps)):
            u=list(upper);u[i]=v[i]-1;visit(tuple(u))
    visit((None,)*len(ps));return len(cores),max(cores.values(),default=0),checked

def main():
    supports=[]
    def walk(ps,U):
        if len(ps)==7:
            supports.append(ps);return
        p=ps[-1]+2 if ps else 5;r=7-len(ps)
        while U.numerator*p**r>2*U.denominator*(p-1)**r:
            if all(p%v for v in range(2,isqrt(p)+1)):walk(ps+(p,),U*Fraction(p,p-1))
            p+=2
    walk((),Fraction(1));print('saturated support choices',supports)
    print('six-prime ceiling',prod(Fraction(p,p-1) for p in (5,7,11,13,17,19)))
    ct=0;largest=0
    for ps in supports:
        n,m,b=cover(ps);ct+=n;largest=max(largest,m);print(ps,n,'cores',b,'upper boxes',flush=True)
    print('total semiperfect cores',ct,'largest',largest,flush=True)
if __name__=='__main__':main()
