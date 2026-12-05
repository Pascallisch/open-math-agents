from math import isqrt,gcd,prod

def prime(p):return p>1 and all(p%d for d in range(2,isqrt(p)+1))

def divs(factors):
    D=[1]
    for p,e in factors:
        D=[d*p**j for d in D for j in range(e+1)]
    return sorted(D)

def sig(factors):return prod(sum(p**j for j in range(e+1)) for p,e in factors)

def sums(D,n):
    b=1
    for d in D:
        if d<=n:b|=b<<d
    return b

C=315;core=[(3,2),(5,1),(7,1)];D=divs(core);S=sig(core);F,U=3,306;W=304;n=630
assert D[-1]==C and S==624 and all(sums(D[:-1],U)>>j&1 for j in range(F,U+1))
assert gcd(C,S)==3 and n%3==0 and n>2*U-F+1 and n<=3*W+2
Y=sums(D,n)
assert not Y>>n&1 and all(p>W and prime(p) and C%p for p in [313,317])
for a in [1,2,4]:
    assert not sums(divs(core+[(313,a)])[:-1],n)>>n&1
    assert not sums(divs(core+[(317,a)])[:-1],n)>>n&1
    assert sums(divs(core+[(313,a),(317,a)])[:-1],n)>>n&1
assert 313+317==630
# Real abundant control with omission of the non-excess but gcd-compatible target 630.
T=[313,631,641,643,647,653]
assert all(prime(p) and C%p for p in T) and len(set(T))==len(T)
af=core+[(p,1) for p in T];N=C*prod(T);S=sig(af);E=S-2*N
all_proper=divs(af)[:-1]
assert E==30167466322447062 and not sums(all_proper,n)>>n&1
left=E; used=[]
for d in reversed(all_proper):
    if 95<d<=left:
        used.append(d);left-=d
assert left==95
used.extend([63,21,7,3,1])
assert len(used)==22 and len(set(used))==22 and sum(used)==E and all(d<N and N%d==0 for d in used)
assert not sums(divs([(3,1),(5,1),(7,1)])[:-1],14)>>14&1
print('first repair beyond one-coin band: 630=313+317; neither alone')
print('abundant control',N,'missing target',n,'actual excess',E,'certificate divisors',len(used))
print('light-sum boundary control C=3,q0=5,q1=7,target=14: residue 2 missing')
