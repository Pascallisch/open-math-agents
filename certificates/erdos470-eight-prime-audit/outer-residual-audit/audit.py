"""Independent integer arithmetic for the exceptional squarefree core M."""
from itertools import product,permutations
from math import prod,isqrt
M=815634435; S=2*M-6; T=M-6
X0=M-4; X1=1359390724; Y0=M+26; Y1=S-23
ALL_HOLES=(2,M-8,M-5,M-4,M-3,M-2,M-1,M+2,S-2)

def prime(n):return n>=2 and all(n%i for i in range(2,isqrt(n)+1))

def check_core():
    base=(3,5,7,11,547,1291)
    ds=sorted(prod(chosen) for chosen in product(*[(1,p) for p in base]))
    assert ds[-1]==M and sum(ds)==S and ds[:4]==[1,3,5,7]
    weights=ds[:4]; sums={0}
    for v in weights:sums.update([z+v for z in sums])
    total=sum(weights)
    assert set(range(total+1))-sums=={2,total-2}
    # A central interval with margin 3 extends as soon as a weight d<=total-5.
    for d in ds[4:-1]:
        assert d<=total-5
        total+=d
    assert total==T and not any(d==2 for d in ds)
    # 2 and T-2 are the only proper holes, by symmetry. Include the core itself.
    def can(z):return 0<=z<=T and z not in (2,T-2)
    possible=set([2,T-2,M+2,M+T-2])|set(range(T+1,M))
    assert tuple(sorted(h for h in possible if not can(h) and not can(h-M)))==ALL_HOLES
    prior=0;gap=0
    for d in ds:
        gap=max(gap,d-prior);prior+=d
    assert gap==6
    first=[a for a in range(M-10,M+70) if prime(a)]
    assert first[:3]==[X0,Y0,M+62]
    high=[a for a in range(S-22,S+60) if prime(a)][:4]
    assert len(high)==4 and (10*M-1)//6==X1
    assert S*(X0+1)*prod(p+1 for p in high)<=2*M*X0*prod(high)
    # With either fixed margin this checks every separately affine inequality.
    for coeff in (4,10):
        Lmax=coeff*Y1+3*X1;delta_hi=2*Lmax-1
        for x,y in product((X0,X1),(Y0,Y1)):
            L=coeff*y+3*x;delta=2*L-1;U=(T-2)*x-1;V=S+T*x+16*y
            assert L<=U and V>=2*L and 2*U+1>=V
            assert S>=x and S+x>=y and S+x*T>=7*y
            assert 2*y+delta<=S+x*T
            assert M*max(x,y)+delta<=S+T*(x+y)
            assert 2*x*y+delta<=S*(1+x+y)
        # In the domain x<y, 2x<=S+y follows directly from x<=S.
        v0=M*X0*Y0
        assert 7*((S-M)*X0*Y0-delta_hi)>=6*v0
        assert 6*v0>=7*Lmax
        # The deficiency D at n bases is increasing in each coordinate whenever
        # it is positive at n-1 bases, since that shorter deficiency is its slope.
        for k in range(4):
            vals=first[:k];D=2*M*prod(vals)-S*prod(a+1 for a in vals)
            assert D>= (6 if not k else 30)


def check_triples():
    holes=ALL_HOLES[:-1]
    assert X1<ALL_HOLES[-1] and Y1<2*X0
    checks=0;deg=[]
    for h0,h1,h3 in permutations(holes,3):
        checks+=1;k=h3-3*h1+2*h0
        if k:
            for mult in range(1,abs(k)//X0+1):
                x,rem=divmod(abs(k),mult)
                if rem or not X0<=x<=X1 or max(h0,h1,h3)>=x or not prime(x):continue
                y=x+(h0-h1)%x
                assert not (Y0<=y<=Y1 and prime(y))
        else:
            # The exact relation forces all three holes into the M-cluster.
            assert min(h0,h1,h3)>=M-8
            delta=h0-h1
            if delta<0:
                assert 2*X0+delta>Y1
            elif delta%2==0:
                deg.append((h0-M,h1-M,h3-M,delta))
    assert checks==336 and deg==[(-2,-4,-8,2)]
    assert M-10 not in holes and M-10<X0
    assert 3*(X1+Y1)==8971978695
    print('fixed-core geometry and propagation verified; ordered triples',checks,'exceptional pattern',deg)

if __name__=='__main__':check_core();check_triples()
