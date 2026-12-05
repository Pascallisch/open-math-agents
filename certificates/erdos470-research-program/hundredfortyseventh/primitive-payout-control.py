from itertools import product
from math import isqrt
from fractions import Fraction as F

def divisors(N):
    return [d for d in range(1,N+1) if N%d==0]

def sums(D):
    x={0}
    for d in D:x|={u+d for u in x}
    return sorted(x)

def gap(seq):
    return max((v-u for u,v in zip(seq,seq[1:])),default=0)

def verify_sorted(C,B,V,A):
    n=C*B
    old=divisors(C)[:-1]
    bds=divisors(B)
    seed=old+list(V)
    ss=set(sums(seed))
    assert all(q in ss for q in range(A,sum(seed)-A+1))
    width=sum(seed)-2*A+1
    g1=gap(sums(old)); g2=gap(sums(old[1:]))
    blocks=[((g2 if v in V else g1)*v,(sum(old)-int(v in V))*v,'old',v) for v in bds[1:]]
    blocks.extend((C*v,C*v,'full',v) for v in bds[:-1])
    for cost,mass,kind,v in sorted(blocks):
        if (kind,v)==('old',383):
            assert (cost,width)==(766,1144)
        assert cost<=width
        width+=mass
    return A,A+width-1

q=383
assert all(q%d for d in range(2,isqrt(q)+1))
assert verify_sorted(15,7*11*q,{7,11},3)==(3,442368)
K=1155
proper=divisors(K)[:-1]
s=sum(proper)
assert (s,gap(sums(proper)))==(1149,2)
Sproper=set(sums(proper))
assert all(t in Sproper for t in range(3,1147))
S=s+K
N=K*q
assert S*(q+1)-2*N==6
assert all(S*(q+1)//(p+1)<2*(N//p) for p in (3,5,7,11,q))
assert F(q,11)>F(11,3)
# For every fresh odd prime q up to 383, the same seed radius suffices at
# every exponent. Larger q at saturation do not quite reach abundance.
assert (S,2*K-S)==(2304,6)
for q in range(13,384,2):
    assert S*q>2*K*(q-1)
    assert S*(q+1)-2*K*q>=6
    assert s-2*3+1>=q
    assert s-2*3+1+q>=3*q
    assert s-1>=2*q
assert 385*6==2*K
print('primitive 442365, full interval [3,442368], exact E=6; incoming block cost 766 and available width 1144')
print('all-exponent control family: all abundant 1155*q^a with fresh odd prime q, a>=1, are semiperfect')

n=3*25*7*17
D=divisors(n)
assert sum(D)-2*n==6 and D[:4]==[1,3,5,7]
assert [d for d in D if d<=14]==[1,3,5,7]
assert 6 in sums(D[:4]) and 14 not in sums(D[:4])
ds=[2*(n//p)-sum(divisors(n//p)) for p in (3,5,7,17)]
assert ds==[1486,114,318,58]
assert all(t in sums([1,3,5]) for t in range(3,7)) and 7>4
print('primitive 8925, actual excess 6 included in [3,6], but 14 omitted so no full central interval at excess')
