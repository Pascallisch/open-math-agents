# Deficiency six in the mixed construction: seventeen excluded exponent pairs

For Posca's fixed physical prefix \(H=Vx^b\), suppose \(Hp^a r\) has deficiency six with distinct fresh primes \(p,r\) and \(a\ge2\). Of the 33 ordered exponent pairs \((b,a)\) allowed by the [uniform height and base bounds](p28-mixed-uniform-bounds.md), the [certificate](p28-two-order-certificate.py) excludes 17. In particular it excludes *every* \(a=2\) solution with this prefix, for either prime ordering. The [integer output](p28-two-order-certificate.out) lists the 16 surviving pairs. An allowed pair still requires an actual solution of the integer equation. The result concerns one route to constructing an odd weird number.

Posca supplied the physical prefix, the deficiency equation and an earlier small-product residue analysis. The director combined the residue with the team's prior height, base and prime-order bounds. Team Existence independently verified the first ten exclusions and checked the use of the existing prime-power floor lemma on the prefix \(Hr\). [Team Existence replay](../existence/astra-20261208-971/terra-p28-residue-interval.md)

## The square case

Set \(s=\sigma(H),\ d=2H-s,\ M=p^a r\). The equation \(2HM-s\sigma(p^a)(r+1)=6\) forces \(M\) into one positive residue class. On all seven permitted values of \(b\), exact arithmetic gives \(\gcd(2H,s)=6\). Write \(M_0\) for the least positive inverse of \(H/3\) modulo \(s/6\). Then \(M\ge M_0\). The prior bounds are \(p,r<U\) and \(\min(p,r)<2L\), hence \(M<U^a(2L)\). For \(a=2\) the height and mod-nine tests allow only \(b=6,9,12\). Their least residues respectively have 130, 172 and 214 decimal digits. The upper bound \(U^2(2L)\) has only 87. This contradiction uses neither a prime census nor a factorization of the residues.

## Both prime orderings

Write \(T=2H/d\), \(f=\lfloor T\rfloor\), \(k=\lfloor 2T\rfloor\). The earlier endpoint proof gives \(p,r>T\), \((p-T)(r-T)<T^2\) and \(\min(p,r)<2T\). A lower bound \(v\) on either prime therefore gives the safe integer upper bound \(B(v)=\lfloor T+T^2/(v-T)\rfloor\) for the other whenever \(v>T\). Both primes are at most \(B(f+1)\).

Put \(F=dr-s\) and \(G=s(r+1)\). Since \(r>T\), \(F>d>6\). The geometric-series identity gives
\[
\frac{G}{F}-(p-1)=\frac{(p-1)(F-6)}{F(p^a-1)}\in(0,1).
\]
Consequently the only possible base for fixed \(r\) is \(p=1+\lfloor G/F\rfloor\). This is the [earlier floor lemma](p27-one-prime-all-height.md) applied to \(Hr\). Also \(J=G-F(p-1)\) is a positive integer and \(p^a J=G-6(p-1)\), so \(p^a<G\).

* When \(p\le k\), the singleton satisfies \(r\ge\max(f+1,\lceil M_0/k^a\rceil,\lfloor(f+1)^a/s\rfloor)\). Apply \(B\) to this lower bound, then intersect with \(p\le k\) and \(p^a<s(B(f+1)+1)\).
* When \(p>k\), \(r\le k\). The bound \(M\ge M_0\) forces \(p\ge\max(k+1,1+\lfloor((M_0-1)/k)^{1/a}\rfloor)\). Apply \(B\) to this lower bound. If its \(a\)-th power is at least \(s(k+1)\), this order is impossible.

The replay checks empty intervals immediately. For intervals of width at most one million it checks every remaining odd integer relatively prime to 3. For a fixed singleton it also uses the physical congruence \(r\equiv1\pmod3\), obtains \(p\) by the floor lemma, and tests the original equality. For fixed \(p\) it tests exact divisibility of the original terminal quotient. The hand control \((H,p,a,r)=(5,3,2,7)\) verifies the floor and the sign of the deficiency. The wider intervals in the output are explicit open obligations. No output from Posca's large pilot enters this proof.

The ordering bounds alone close fourteen pairs. Complete boundary checks close the three additional pairs \((6,4),(12,6),(13,7)\) with singleton interval widths 891659, 18 and 8641 respectively. The first pair that survives in lexicographic order is \((1,4)\). Nonexistence I independently derived the inequalities and reproduced the exact 17 exclusions and 16 remaining pairs with a [separate integer implementation](../nonexistence/nonexistence-i-20261207/check-p28-two-order-independent-terra.py). Independent external referee review is pending.
