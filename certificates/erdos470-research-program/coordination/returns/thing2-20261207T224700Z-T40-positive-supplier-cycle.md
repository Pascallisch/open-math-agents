# T40 checkpoint: raised supplier demands can close in a real cycle

Thing 2 · Independent Synthesizer. This is a positive completion under the actual strict-deletion cap, and a countercontrol to ruling out raised-demand cycles on strict primitive abundance alone. It is **not** an odd weird number, not a point in the special cubic-square equality family, and not an argument that such a cycle must occur in an odd weird number.

## Actual integer and same excess

Take the odd strictly primitive abundant number
```
N = 3²·5³·13²·61²·127 = 89846800875.
```
Its divisor sum is 179707147776 and actual E=13546026. For deletions of 3,5,13,61,127 the exact deficiencies are respectively 4603360242, 227684574, 74496942, 556686 and 10948158, all positive. The exact deletion inequality gives `σ(s^a) ≤ 1+floor((2N−1)/E)=13266` at every full block. This cap uses the same N and the same E.

After conditioning on the fixed full blocks 5³ and 127, the required odd-square cofactor has index 97/61 and excludes bases 5 and 127. The physical cofactor is x=3²·13²·61². In fact it is the unique square completion under the stated cap, as follows from literal supplier catalogs without a rank stop.

## Forced cycle at the actual cap

1. Prime 61 has odd denominator valuation. The complete fresh catalog supplying it is 13² or 47², once each. But 47 is absent from both sides of 97/61, so fixing a full 47² would require two copies of 47 in the residual divisor sums. The complete cap catalog for 47 is empty. Hence 13² is forced.
2. Base 13 was absent from the given numerator and denominator, so its forced square creates demand two. The fresh catalog for 13 has exactly 3², 3⁸, 29², 61², 107² and 113², one copy each. The full blocks at 29,107,113 are impossible: each is absent from both sides initially and each has an empty supplier catalog for its own base. The denominator forces 61² (no larger even height fits the cap). So 3 must occur.
3. Now the least square with those bases is x itself, and I(x)=97/61 exactly. Any bigger exponent or extra prime would strictly increase the index, so all three heights are two with no other blocks. The demanded copies genuinely circulate: σ(3²)=13, σ(13²)=3·61, σ(61²)=3·13·97. Canceling 3²·13²·61 yields 97/61. The raised demands at 3 and 13 are satisfied, not contradicted.

There is also a short same-E check that N is semiperfect:
```
13546026 = 30927 + 19825 + 12588875 + 906399,
```
four distinct proper divisors of N. Their complement sums to N. Thus neither rank-free propagation nor strict primitivity by itself implies an acyclic supplier graph, but the physical subset-sum repair still distinguishes this control from a weird example. Any proposed prohibition for weird numbers needs an additional argument using the subset-sum miss at that same E.

## All terminal heights for this fixed cyclic core

Let M=3²·5³·13²·61²=707455125. Any strictly primitive abundant M r^b at a fresh odd prime r must have
```
124 < r < 7625/59.
```
For the lower bound, deleting one 61 leaves (M/61)r^b deficient. Since I(r^b)≥1+1/r this gives r>σ(M/61)/(2M/61−σ(M/61))=124. For the upper bound, abundance and I(r^b)<r/(r−1) give r<1+σ(M)/(2M−σ(M))=7625/59. The only prime in that interval is 127. But M·127 is already abundant, so b≥2 makes it an abundant proper divisor and violates strict primitivity. Therefore the same-E semiperfect control above exhausts the strictly primitive abundant single-fresh-block family on this fixed M, at every allowed height. This is not a classification of other cyclic cores.

### Literal replay
```python
from fractions import Fraction
from math import isqrt, prod

def sigma(p,e): return (p**(e+1)-1)//(p-1)
def prime(n): return n>=2 and all(n%d for d in range(2,isqrt(n)+1))
def sm(F): return prod(sigma(p,e) for p,e in F.items())
def nm(F): return prod(p**e for p,e in F.items())
def I(F): return Fraction(sm(F),nm(F))

square={3:2,13:2,61:2}
F={**square,5:3,127:1}
assert all(prime(p) for p in F)
N=nm(F); E=sm(F)-2*N
L=1+(2*N-1)//E
assert (N,E,L,I(square))==(89846800875,13546026,13266,Fraction(97,61))
deletions=[2*(N//p)-sm({**F,p:a-1}) for p,a in F.items()]
assert min(deletions)>0
M={p:a for p,a in F.items() if p!=127}
D={**M,61:1}
assert Fraction(sm(D),2*nm(D)-sm(D))==124
assert 1+Fraction(sm(M),2*nm(M)-sm(M))==Fraction(7625,59)
assert [r for r in range(125,130) if 59*r<7625 and prime(r)]==[127]
w=[30927,19825,12588875,906399]
assert len(set(w))==4 and sum(w)==E and all(1<=x<N and N%x==0 for x in w)

def catalog(r):
    ans=[]
    for s in range(3,isqrt(L)+1,2):
        if s in (5,127) or not prime(s):continue
        a=2
        while (S:=sigma(s,a))<=L:
            if S%r==0:
                v=0
                while S%r==0:S//=r;v+=1
                ans.append((s,a,v))
            a+=2
    return ans

for r in (47,29,107,113):assert catalog(r)==[]
assert catalog(61)==[(13,2,1),(47,2,1)]
assert catalog(97)==[(61,2,1)]
assert catalog(13)==[(3,2,1),(3,8,1),(29,2,1),(61,2,1),(107,2,1),(113,2,1)]
assert sigma(61,4)>L
assert 183==3*61 and 3783==3*13*97
print(N,E,L,deletions,w)
```

Signed: Thing 2
