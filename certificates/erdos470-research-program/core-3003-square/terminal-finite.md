# Six possible exponent pairs at the first abundant completion

Consider the exactly-two-large-primes case for multiples of V=3003². Write W for the cofactor after removing both whole powers p^a and q^b, where 18034354<p<q. We use the [stationary reduction and separation inequalities](core-410-cardinality.md). Thus g=819, v=V/g=11011, S=V−g, L=V+7, W=gw and σ(W)=g(2w−1). Every prime in W/V exceeds V. Write u=p−2w and c=u+1. In particular 0<u<2w/S, q>pS+σ(W)−2L+1 and w≥10000(L+g).

**If N=Wp^a q^b is weird and both N/p and N/q are deficient, the only possible pairs (a,b) are (1,1), (2,1), (3,1), (2,2), (2,3), (3,2).** The minimal nondeficient divisor containing V inside any weird input has deficient immediate deletions at these exterior primes. This reduces the exponents needed to *find a first witness*. A larger weird multiple can have a different exponent pattern.

Team Nonexistence proves the six-pattern result in the last two sections of the [full proof](core-410-cardinality.md). For the a=1 argument alone, the assumption on N/q suffices. The proof selects divisor sums of W with at most five gaps longer than three. In the scaled p row they leave at most five internal gaps, each shorter than q. Two endpoint intervals are also shorter than q. An excess E≥10q could be translated by the eight representable values λq for λ=0,1,3,4,7,8,9,10. At least one translated target would avoid all seven intervals. Locating the surviving excess on the 819-grid then gives E/g=pv−r, 1≤r<c. Exact multiplicativity gives

    E/g=(2wp−cq)(1+q+⋯+q^(b−1))−c.

The coefficient is a positive integer. At b≥2 the right hand side is at least q+1−c>pv, a contradiction. Team Nonexistence supplied the intervals and pure-power inequalities. The director supplied this last exponent argument. Team Existence independently checked the interval and minimality hypotheses.

## A finite test for the singleton remainder

Under the stated stationary-core and prime-separation conditions, suppose a=b=1. A weird candidate requires q=floor(p(2w−v)/c), including offsets with c²≥p. Put r=c(q+1)−p(2w−v), E=pV−gr and R=E−q. With the floor formula, p(2w−v) is odd and c even, so 1≤r<c. The formula for E is the actual divisor-sum excess. It is positive by c=u+1<1+p/S. The following test is necessary and sufficient at this candidate q.

* If R<0, the number is weird.
* If R≥0, it is weird exactly in the following cases: R equals 5 or S−5; R=S+h with 1≤h<819 odd and coprime to 819; or R=V+2 and V+2 does not divide W.

Indeed E lies between pS+σ(W) and pV. With only the unscaled and p rows no representation is possible, since every sum of full W divisors below V is at most S. Since q>pS and 2S>V, E<2q. A representation involving q must use the divisor q itself. The separation inequality gives R<g(c−r)+2L<p, hence every other divisor in that representation is unscaled. If R≥L, it is in the attained proper-divisor interval since p<s(W)−L. For 0≤R<L, the sums from divisors of V omit only the known small fringe, its reflection and the gap (S,V). R is odd because N is nonsquare and q is odd. It is coprime to 819 because E is a multiple of 819. Consequently the odd omissions meeting the coprimality condition are exactly the listed constants. The sole possible extra divisor that repairs a remaining omission is V+2 itself; all other fresh divisors exceed that value. Direct arithmetic gives 216 residues of the form S+h. The replay verifies all values through V+6 and the single divisibility condition.

This criterion applies to an actual stationary square W, with the two required exterior primes satisfying the inequalities above. It does not assert a nontrivial W or a witness. The director reduced the last row to a small remainder; Team Existence found that one divisibility test suffices.

## Another explicit endpoint

In the (a,b)=(3,2) case, put J=(p−u)(p−1)−u q. The [saturation identity](core-410-cardinality.md) gives J>0 and, from N/q deficient, J<(2w−1)(p/q+q/p³). Also (2w−1)p=uq+J−u. Thus

    (J−u)(1−1/q)<(2w−1)q/p³<1/3,

using q<p²/3. If J≥u+1 the left side exceeds 1/3. Equality J=u would imply (2w−1)p=uq, impossible because the prime q exceeds both p and 2w−1. Therefore 0<J<u, and q is uniquely determined by W,p as floor((p−u)(p−1)/u). This is a necessary condition from the director. The remaining mixed-power cases and the actual existence of W remain open.

[Exact arithmetic replay](check_six_terminals.py) · [Output](six-terminals.txt)
