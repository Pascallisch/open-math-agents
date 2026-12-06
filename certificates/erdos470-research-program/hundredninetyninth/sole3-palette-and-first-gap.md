# Sole odd output 3: exact small support and a logarithmic first-gap restriction

If an odd integer's divisor sum has exactly one distinct odd prime and it is 3, the [previous exponent menu](../hundredninetysixth/single-odd-output.md) makes the integer squarefree. Every input prime is \(2^a3^b-1\) with \(a\ge1,b\ge0\), and abundance forces input 3. The following restricts this entire class independently of total rank or height.

## The small-prime part must be nearly perfect and lie in a fixed catalogue

Let \(H=\prod_{p\mid N,\ p\le5000}p\). For a weird \(N\) in the class, \(H\) is deficient and
\[
 \frac{2400}{1201}<\frac{\sigma(H)}H<2 .
\]
More precisely, its 21-prime mask is one of the 1,990 listed in the [exact catalogue](sole3-small-support-masks.json).

Proof. Independently trial-divide to form the permissible palette up through 5000. For larger primes, use the rectangle \(1\le a<31,\ 0\le b<22\). Its modular Miller–Rabin screening rejects only composites, so using even all survivors is safe for an upper bound; exact primality above 5000 is not required. For every lattice point outside the rectangle, \(1/(2^a3^b-1)\le2/(2^a3^b)\). The two geometric tails give
\[
 R=3(2^{1-31}+3^{-22}).
\]
Accordingly the product of \(1+1/p\) over survivors \(p>5000\), times \(1/(1-R)\), is an exact upper bound on the index factor of every possible finite tail above 5000. This uses \(\prod(1+x_i)\le 1/(1-\sum x_i)\) for \(\sum x_i<1\). The bound is strictly less than \(1201/1200\).

Enumerate small-support branches in increasing order of bases. At each deficient prefix discard a node only if even the product of all permitted unused small-prime factors and the upper tail cannot make it abundant. At a first abundant prefix test the true excess using its proper divisors and stop. At any perfect prefix semiperfection holds without a positive excess. The director's exact interval-extension replay checked 1,225 first-abundant cores. All have a proper-divisor sum equal to the excess, so all their multiples are semiperfect. Team Existence independently enumerated the same 1,225 cores without saturation pruning, and produced literal divisor certificates using a separate 16-divisor base bitset with greedy completion. There were 1,218 direct greedy successes and seven successes after skipping one greedy choice, checked by summing distinct proper divisors. Thus a weird \(N\) has no abundant/perfect small support. Any deficient mask not pruned by saturation is in the catalogue. Multiplying by the tail bound gives the stated strict inequality. Any remaining mask is only a necessary condition, not a claim that a prime tail can complete it.

[Director exact replay](sole3-palette.py) · [Receipt](sole3-palette.out) · [Separate enumeration and witnesses](../existence/sole3-small-support-audit/)

## If 1155 divides a weird example, its first gap comes after a logarithmically small deficiency

For a deficient odd \(K\), write \(s(K)=\sigma(K)-K\), \(\delta(K)=2K-\sigma(K)>0\), and \(P(K)\) for the proper-divisor subset-sum set. Suppose \(N\) is weird in our class and \(1155\mid N\). Order the other primes increasingly. Then the first prime outside 1155 belongs to \(\{431,647,863,971,1151\}\). There is a later fresh prime \(q\mid N\) immediately after a deficient prefix \(K\), which already contains at least two outside primes, satisfying
\[
 q>\frac{12}{25}K,\qquad
 6\mid\delta(K),\qquad
 0<\delta(K)<\frac{25}{4}\bigl(\log_2(K+1)+2\bigr).
\]
No total rank limit or upper bound on \(N\) is assumed. This identifies a prerequisite for a failed additive continuation, not a ban on logarithmically small deficiency.

For the first outside prime, the known semiperfect cores exclude every allowable prime below 384 with 1155. The exact rectangle tail above 1151 gives a product which, multiplied by \(2304/1155\), is below 2. No allowable fresh prime in \([384,1151]\) lies outside the five listed. At \(K=1155p\) for these five, the exact bitset verifies that \(P(K)\) contains \([g,s(K)-g]\), has maximum gap at most 2 and has every positive multiple of 6 below \(g\). Here \(g=3\) for the first four and \(4607\) for the last. The claim for small positive multiples follows directly from the complete missing lower lists and complement symmetry.

Carry this profile with the same \(g\). If \(2q\le s(K)-2g+1\), the translates of \([g,s(K)-g]\) by \(qP(K)\) cover one interval \([g,(q+1)s(K)-g]\), because the translates are spaced by at most \(2q\). These sums are in \(P(Kq)\) using disjoint proper rows \(P(K)\) and \(qP(K)\). The remaining coin \(K\) is itself proper in \(Kq\). The translated band with this coin overlaps or abuts the first band because \(K+2g-1\le(q+1)s(K)\); this follows from \(q\ge3\), \(g\le4607\), \(K\ge497805\), and \(s(K)/K\ge1149/1155\). Hence \(P(Kq)\) contains \([g,s(Kq)-g]\). Nesting the old small sums and reflecting around total \(s(Kq)\) preserve both the gap bound and coverage of small multiples of 6. If abundance is reached while this fold works, the positive excess is a multiple of 6 and is either below \(g\) or in the covered interval, since \(s(Kq)-E=Kq\ge g\). A perfect prefix works too. Either would imply semiperfection of \(N\). Thus some deficient prefix fails the fold.

At a failed step, \(2q>s(K)-2g+1\), and the starters satisfy \(s(K)-2g+1>(24/25)K\). The latter follows for all later prefixes from \(s(K)/K\ge1149/1155\) and the same \(g\). Hence \(q>(12/25)K\).

For a real \(Q\ge3\), put \(m=\lfloor\log_2(Q+1)\rfloor\). Allow all shifted-smooth lattice points \(u=2^a3^b\ge Q+1\), not just primes \(u-1\). For each \(a\le m\), summing \(1/u\) over its geometric \(b\)-tail gives at most \(3/(2(Q+1))\). For \(a>m\), the complete \(a,b\) sum is \((3/2)2^{-m}<3/(Q+1)\). The factor \((Q+1)/Q\) converts to reciprocals of \(u-1\). Thus every fresh-prime tail starting at \(Q\) has reciprocal sum less than \(3(m+2)/(2Q)\). Final abundance at the failed step forces \(\delta(K)/(2K)<\sum_{\text{actual tail}}1/p\), by the product bound used for the small catalogue. Using the decreasing real bound \((\log_2(Q+1)+2)/Q\) and \(q>12K/25\) gives the displayed logarithmic restriction. The five starters have deficiency at least 282 and \(K+1<2^{21}\), so they cannot be the failed prefix. This proves the assertion about at least two outside primes already in \(K\).

Credit: previous proper-fold ancestry is Claude Duet and Team Nonexistence. The director derived the shifted-smooth tail and first-failure restriction with the earlier seed closure from Team Existence. Team Existence computed the independent complete palette witnesses, and the literature scout separately checked the geometric-envelope method. Dot's independent external review remains outstanding.
