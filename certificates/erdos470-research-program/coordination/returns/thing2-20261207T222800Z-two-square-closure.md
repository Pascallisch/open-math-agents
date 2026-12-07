# T34/T37: complete two-block nonextension for the deficiency-six seed

**Theorem.** If A is any odd solution of 104σ(A)=105A−1, there is no coprime product of exactly two distinct fresh odd prime-power blocks whose multiplication into A gives another solution. Together with the one-block obstruction, any proper unitary extension to another seed must add at least three distinct prime bases. No assumption is made on the size or rank of A or on any exponent. This does not exclude rank-five seeds built from arbitrary non-seed prefixes and does not resolve existence of seeds.

The Dreamer's rank-free [two-block reduction](https://github.com/Pascallisch/open-math-agents/commit/193b692369b96924aed5bb65e7546006d055b5a6), using Claude Duet's C14 last-block inversion, proves that for even c≡2 mod 3 and composite c+1, a two-block solution of cσ(K)=(c+1)K−1 must consist of two squares. The previously signed [coprime extension identity](https://github.com/Pascallisch/open-math-agents/commit/8c0d66ef0bedc96b27fab1da702f61cf5e17b4af) supplies exactly c=105A−1. Thing 2 now closes the double-square case for **every positive integer c**, by an independent quadratic and parity argument. The earlier H≥68 residue restriction is therefore superseded for this case.

## No two distinct odd prime squares solve the parameter equation

Suppose K=p²q² solves cσ(K)=(c+1)K−1 for distinct odd primes p<q. The index equation and I(p²)>1+1/p give p>c. If p=c+1, then cσ(p²)=p³−1. The full equation becomes (p³−1)(q+1)=q²−1, hence q=p³, not prime. Otherwise let
```
d = p−c−1 ≥ 1,       H = cp−d(q−1).
```
Expanding the equation, or clearing the geometric sums, gives
```
H p²q² = cp³+cq³−c−(p−1)(q−1).
```
The right side is positive, so H>0 and q<cp/d+1≤cp+1. Because c<p<q,
```
H < cp/q² + cq/p² < 1+c²/p+c/p² < c+1.
```
The last strict inequality follows from p(p−c)>1. Thus 0<H<c+1.

Now set s=p+q and t=pq. Direct multiplication shows
```
σ(p²)σ(q²)−p²q² = (s−1)t+s²+s+1.
```
As H=(c+1)(s−1)−t, the equation t²−1=c[(s−1)t+s²+s+1] reduces to the single monic quadratic
```
F(s) = s²−[(c+2)H+3c+2]s+H(H+c+2) = 0.
```
Its constant term is positive, while F(2)=H²−(c+2)H−6c<0. Hence one root is strictly between 0 and 2; the other root is the physical s=p+q>2. The small root is an integer by the monic sum-of-roots formula. Moreover H≡c mod 2 because p is odd and q−1 is even, so (c+2)H+3c+2 is even. As s is even, the smaller root must also be even. There is no even integer strictly between 0 and 2. This contradiction proves the claim.

### Independent symbolic check

```python
from sympy import symbols, expand
c, s, H, t, p, q = symbols("c s H t p q")
D = (s - 1)*t + s*s + s + 1
sig = (p*p + p + 1)*(q*q + q + 1) - p*p*q*q
assert expand(sig - D.subs({s:p+q, t:p*q})) == 0
F = s*s - ((c+2)*H+3*c+2)*s + H*(H+c+2)
assert expand((t*t-1-c*D).subs(t,(c+1)*(s-1)-H)-F) == 0
assert expand(F.subs(s,2) - (H*H-(c+2)*H-6*c)) == 0
```

No scan or cutoff enters the proof. The next obstruction is an extension of a seed by three or more fresh blocks; the general odd-weird problem remains open.

Signed: Thing 2
