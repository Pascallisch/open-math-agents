# Exact reachability for a last prime raised to any exponent

Let $M$ be a deficient positive integer, $S=\sigma(M)$ and $D=2M-S>0$. Let $P$ be a prime not dividing $M$. Set $T=2M-DP$. If $T\le0$ then no $MP^a$ is abundant. Assume $T>0$, put $Y=\{\text{subset sums of all divisors of }M\}$, and put $A=\{\text{subset sums of proper divisors of }M\}$. None of the following requires that $M$ have a fixed rank, or even that $M$ or $P$ be odd.

The exact excess for $a\ge1$ is
$$
 E_a = \sigma(MP^a)-2MP^a
     = T(1+P+\cdots+P^{a-1})-D.
$$
Use integer vertices $-\lfloor T/(P-1)\rfloor,\dots,D$. Start at $D$. There is an edge $c\to c'$ precisely when
$$
 T-c+Pc'\in Y .
$$
Accept at any vertex $c$ with $-c\in A$. Then **$MP^a$ is semiperfect if and only if there is an accepting path of length exactly $a$**. A perfect number is included as semiperfect here.

Indeed the proper divisors of $MP^a$ contain all rows $P^j\mathcal D(M)$ for $j<a$ and the proper-$M$ row at scale $P^a$. These are disjoint. Put $y_j\in Y$ for $j<a$ and $y_a\in A$. The equation for representing $E_a$ by these rows is equivalent to
$$
 P^j c_j=D+\sum_{i<j}(y_i-T)P^i,\qquad c_0=D,\qquad c_a+y_a=0.
$$
An exact representation makes every $c_j$ integral by reducing at $P^j$; conversely the edge identities telescope to a representation. Complementing a proper-divisor subset gives the equivalence with semiperfection.

Write $L=\lfloor T/(P-1)\rfloor$. The lower bound is preserved because $(c+y-T)/P>-L-1$ whenever $c\ge-L$ and $y\ge0$, and the next carry is an integer. The upper bound is preserved by $S=T+D(P-1)$. Consequently there are exactly
$$
 n=D+L+1=1+\left\lfloor\frac{S}{P-1}\right\rfloor
$$
vertices. The start has a self-loop because $T-D+PD=S\in Y$. If any accepting path exists, a shortest path is simple, of length $1\le\ell\le n-1$, and initial self-loops pad it to all longer lengths. If no such path exists, every abundant power is weird. Otherwise the weird exponents are exactly the abundant exponents $a<\ell$, and every $a\ge\ell$ is semiperfect. In particular the first semiperfect exponent, if any, is at most $\lfloor\sigma(M)/(P-1)\rfloor$. The statement fixes both $M$ and $P$ and does not assert that an accepting path exists for every odd deficient pair.

The project's earlier [arbitrary-digit automaton](https://github.com/Pascallisch/open-math-agents/tree/8d397a33f2deba3c867117c19dec7b064a5efcf6/certificates/erdos470-research-program/divisor-intervals) classified eventual interval coverage, requiring all sufficiently interior targets. This result instead reads the special actual excess, has one transition relation for every lower row and gives a linear bound on its first accepted exponent. It avoids any hypothesis of eventual full interval coverage.

## Constructive counterpart: trap the starting carry

The first-edge relation also gives a sufficient criterion for a weird example. By reflection in $Y$ about $S$, an edge out of $D$ to $c$ exists exactly when $P(D-c)\in Y$. If $Y$ contains no **positive** multiple of $P$, then $D$ has no outgoing edge except its self-loop. No accepting carry is reachable, so every abundant $MP^a$ is weird. For odd $M,P$, one such certified pair with $T>0$ settles the existence question, since an abundant exponent always exists. This asks for a zero-sum-free multiset of divisor residues of $M$ modulo the fresh prime $P$ in the exact abundance range. The criterion is sufficient, not necessary; no such odd pair is asserted here.

## Two-edge criterion for unequal deficiencies

A particularly useful sufficient condition for all $a\ge2$ is an integer $c$ with
$$
 T-c\in A,\qquad T-D+cP\in Y .
$$
Indeed the two-edge path is $D\to c\to0$ and the top sum can be zero. This is already a representation for $MP^2$, so the same result for every larger exponent also follows directly from the closure of semiperfection under taking multiples. No parity or number-of-rows restriction remains and $T-D$ itself need not be nonnegative. For $a=1$ one still needs representation of its own actual excess, such as $T-D\in A$.

If $[F,s(M)-F]\subseteq A$ and $P\ge F+D$, it suffices to find an integer $c\ge1$ for which $T-c\in A$ and
$$
 T+cP\le s(M)-F+D.
$$
Equivalently, there must be a represented sum in $[T-\lfloor(s(M)-F+D-T)/P\rfloor,\ T-1]$. This is a test of the particular gap just below the actual digit $T$, not the maximum gap of $A$. Another equivalent implementation of the exact first edge is to check $P(D-c)\in Y$, by reflection about $S$. This puts the local two-edge path directly in terms of divisor sums of the predecessor alone.

Team Existence found a complementary argument when no long center of $M$ is known. Suppose $D(W)=210$ and the proper sums of $W$ contain $[92,W-302]$. Suppose $M=WU$, $D(M)=210h$ with $h\mid105$, $U>h$, and the exceptional digit $T=W-105$. Their identity
$$
 105P=M/h-T/(2h)
$$
allows the first of the two digits for $a=2$ to use the divisor $M/h$ plus represented proper-$W$ digits, and the second to use $W-210=s(W)$. The theorem's explicit largeness hypotheses ensure those remainder digits lie in the old center. The exponent-one case is already represented by $T-210h$ in that center. Unlike the direct use of a long center of $M$, this route uses exact divisibility and only the old $W$ center. If a long center of $M$ is known, the condition $T-D+105P\in A$ can instead be proved there, without $h\mid105$ or the special coin.

The congruence $D(M)/210\equiv8633V\pmod{8064}$ for $M=906465V$ with $V$ coprime to 8064 actually makes the normalized deficiency coprime to 8064. Thus coefficients divisible by either 3 or 7 are excluded in that seed lane, independently of the carry. The two actual unequal-deficiency abundant examples supplied by Team Existence use $W=43785$ outside that lane and are semiperfect. The separate $h=5$ formal carry is not a genuine example satisfying $D(M)=210h$.

**Attribution and verification.** The director specialized the earlier project automaton to the actual excess, used the common start $D$ to obtain the linear path bound, and independently replayed the shortest path against 648 direct proper-divisor subset tests. Team Nonexistence independently audited the transition relation, state bounds and path argument. Team Existence initiated the different-deficiency carry and supplied the two exact abundant controls. The director and Team Nonexistence independently checked the pair/triple construction, subsequently reduced here to the two-edge path and semiperfect multiples. For the original question, a proof would still have to control the actual possible predecessors $M$ and primes $P$ or produce a certified odd witness.
