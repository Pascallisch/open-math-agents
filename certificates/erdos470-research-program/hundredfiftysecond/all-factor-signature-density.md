# The exact-deficiency numerator-prime screen has density one quarter

For the exact predecessor \(8633V-8064\sigma(V)=1\), set \(A=8633=89\cdot97\). Let \(r^a\parallel V\) be the only old prime block with odd exponent, so \(r\equiv1\pmod8\), and set \(m=a+1\), even. This is the [prior exact-deficiency lane](../hundredfortyninth/prior-cap-synthesis.md), not a universal description of odd weird integers or even of all possible precursors. Team Nonexistence supplied the compact exact 48 and 140 proofs. The director derived the density mechanism, infinite prime-signature transfer and many-kernel refinement. Team Nonexistence independently proved and recomputed these.

For every \(w>1\) dividing \(m\), the odd part \(W\) of \(\Phi_w(r)\) divides \(\sigma(V)\). The equation forces \((Ar/W)=1\), with \(\gcd(AV,W)=1\). Since \(\Phi_w(r)\equiv1\pmod r\) and \((2/r)=1\), reciprocity gives \((r/W)=1\). Thus \((A/W)=1\). The odd-part removal does not affect the signs at 89 or 97, since 2 is square at both. Consequently every mandatory cyclotomic factor must give a nonzero and matching pair of signs at the two numerator primes.

Define the **screen** to accept an even m if there is one pair of nonzero residues \((x\bmod89,y\bmod97)\) for which
\[
 chi_{89}(\Phi_w(x))\chi_{97}(\Phi_w(y))=1
 \quad\text{for every }w>1,\ w\mid m.
\]
It is necessary in the unique-odd-exponent case but by construction not sufficient for the equation. One pair must work at all factors.

## Small forbidden divisors and the many-kernel refinement

Direct monic polynomial division and exact residue checks show that each of 48, 60, 84, 132 and 140 is forbidden, along with all its multiples. For 48 the six mandatory w values \(3,6,12,16,24,48\) already remove all 8,448 unit pairs. They leave in sequence \(4138,2024,896,256,128,0\). At 140, use the nine factors \(5,7,10,14,20,28,35,70,140\), leaving \(4168,2081,986,496,308,156,78,24,0\). See [direct cross-check](check-cyclotomic-core.py) and [independent 140 replay](check-140-successor-independent.py). An exploratory derivative-factor screen through 20,000 finds 507 divisibility-minimal excluded even successors, not 507 excluded input ranks. The smallest listed is 48; this exploratory count is not used for the proofs below.

There is also a partner implication at any kernel rank. Write the full squarefree kernel as \(K=rK_0\), where r is any selected odd-exponent block with \(r\equiv1\pmod8\). If \(48\mid m\), then at least one of those six factors has \((K_0/W)=-1\), hence some other odd-exponent prime supplies the negative sign. Indeed \((r/W)=1\) still holds, so all-positive partner signs would contradict the exact 48 certificate. In particular if \(r\equiv17\pmod{24}\) and \(r\equiv1\pmod {K_0}\), then \(K_0\equiv1\pmod{24}\) from the precursor congruence. The w=3 odd factor is 3 mod \(K_0\), which is square in Jacobi symbol there. The w=6,12,24,48 factors are 1 mod \(K_0\), and the odd part at 16 is also 1 there. Reciprocity confirms all signs positive, an impossibility. No distinct-partner conclusion is drawn.

## An infinite transfer from 140, rather than more height checking

Let \(M=1056\cdot89\cdot97\), so 1056 is the least common multiple of 88 and 96. Take any primes \(\ell_1\equiv5\pmod M\) and \(\ell_2\equiv7\pmod M\). The screen also forbids \(4\ell_1\ell_2\) and its multiples. To see this for each mandatory cyclotomic, replace the labels 5 and 7 by those primes in the divisor lattice of 140. For an output prime \(p=89,97\), every corresponding integer divisor d is unchanged mod both \(p-1\) and p. Thus the Möbius product
\[
 \Phi_w(x)=\prod_{d\mid w}(x^d-1)^{\mu(w/d)}
\]
has identical specialized values at a unit x when none of the terms vanish. At a vanishing factor, \(p\nmid d\), so the zero is simple. The first nonzero coefficient \(d x^{d-1}\), each zero/nonzero status, and the signed multiplicities in the product are all preserved by the replacement. This gives the same specialized zero pattern and the same nonzero value after cancellations. It proves exact transfer of every sign test, not just a generic equivalence of orders.

For comparison, the [prime-class classifier](successor-prime-classifier.py) gives a related infinite transfer from 12. For each prime \(\ell\) coprime to \(2\cdot3\cdot11\cdot89\cdot97\), signatures at \(12\ell\) depend only on \(\ell\bmod1056\) and \((\ell/89),(\ell/97)\). For \(d\mid12\), the new factor is \(\Phi_{d\ell}(x)=\Phi_d(x^\ell)/\Phi_d(x)\); at a simple root use the ratio of the first derivatives, including the factor \(\ell x^{\ell-1}\). Only \(\chi_p(\ell)\) matters for that factor because the exponent \(\ell-1\) is even. Exactly 588 of the 1,280 available signature classes forbid \(12\ell\), including all four character choices at residues 5 and 7 modulo 1056. Two independent algorithms give the same counts. This is an additional necessary test, not a claim about actual distribution of exponents in solutions.

## Exact density and a limitation of this approach

**Every even \(m\equiv2\pmod4\) passes this screen.** Fix the unit residues \(x=34\pmod{89}\), \(y=22\pmod{97}\), both square roots of −1. Both are squares, but \(1+x\) and \(1+y\) are nonsquares. The w=2 signs therefore match. For odd \(w>1\), \(\Phi_w(i)\) is a Gaussian unit: all factors \(i^d-1\) in the Möbius formula have absolute value \(\sqrt2\), and the sum of their Möbius weights is zero. The resulting Gaussian integer has absolute value one. For \(w=2u\) with u odd and greater than one, use \(\Phi_{2u}(i)=\Phi_u(-i)\). Such Gaussian units give positive signs at both residues. No higher power of 2 divides m, so every required factor has passed. This is a residue witness, *not* an exact solution or even a claim that its actual prime factors satisfy all constraints.

On the other hand, an accepted multiple of 4 must omit all primes from **at least one** of the two reduced progressions \(5\bmod M\) and \(7\bmod M\), by the transfer from 140. The reciprocal prime sum of each fixed progression diverges. By the Chinese remainder theorem, omitting any finite list of those primes has density \(\prod_p(1-1/p)\), tending to zero as the list grows. Thus the accepted multiples of 4 have density zero. Combining with the universal Gaussian pair gives the **exact natural density 1/4 among all positive integers, or 1/2 among even successors**, for this specific screen.

This identifies the main output limitation: at successor two-adic valuation one, even using *every* cyclotomic factor at 89 and 97 will never suffice. A stronger argument must use the factorization of those values, other output primes, possible partner signs, or exact arithmetic beyond these residue tests. Arbitrary kernel rank remains open, and no solution of the exact predecessor equation or of Erdős 470(i) is claimed.

## Several odd-exponent primes with a fixed companion kernel

The transfer also applies conditionally beyond a unique odd-exponent block and gives another density-zero result. Let \(K=rK_0\) be the full squarefree kernel and fix the nontrivial product \(K_0\) of the other odd-exponent primes. Its largest prime \(t\) exceeds 11: in this precursor lane every base is at least 17, since a smaller one would give \(I(V)\ge14/13>8633/8064\). Set \(\Lambda=\operatorname{lcm}_{u\mid K_0,\ u\text{ prime}}(u-1)\). The prime t divides neither M nor \(\Lambda\), nor the product of the other partner primes. Hence there is a reduced CRT progression of primes \(\ell\) that are 1 modulo \(M\Lambda\) and every other partner prime but nonsquare modulo t.

If \(r\equiv1\pmod t\), no such \(\ell\) can divide the successor m. Indeed \(W=\Phi_\ell(r)\) would be an odd output divisor. Modulo 89 or 97 it is 1, regardless of the r residue: in residue class 1 use \(\ell\equiv1\), and elsewhere use exponent \(\ell\equiv1\bmod p-1\). Modulo an old partner \(u\ne t\) it is 1 by the same dichotomy, now using \(\ell\equiv1\bmod u(u-1)\). Modulo t it is \(\ell\), and modulo r it is 1. Consequently \((A/W)=+1\), but \((K/W)=(W/K)=-1\) since \(K\equiv1\pmod4\). This violates \((AK/W)=1\).

As the selected successor must avoid a fixed reduced prime progression, it belongs to a density-zero set, **pointwise for fixed \(K_0\)** on the branch \(r\equiv1\bmod t\). In particular this covers all selected successors divisible by \(t-1\): the other case \(r\not\equiv1\pmod t\) already gives \(t\mid\sigma(r^a)\) by the geometric sum since \(t-1\mid m\), contrary to coprimality of V and its divisor sum. No condition on r modulo the smaller companions is imposed in this argument. No density statement follows over simultaneously varying \(K_0\) and m.
