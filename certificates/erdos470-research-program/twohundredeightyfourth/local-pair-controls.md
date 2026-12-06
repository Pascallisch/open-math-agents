# Complete finite local-pair controls near first abundance

Fix \(8\mid M\), residues \(a,b\bmod M\) with \((a,M)=1\), an exponent \(e=3^j-1\) with fixed \(j\ge1\), an arbitrary positive prime floor, and an arbitrary positive absolute-deficiency floor for nontrivial proper divisors. The pair \((a,b)\) is feasible for an odd integer \(n\) with \((n,\sigma(n))\equiv(a,b)\pmod M\) exactly when the following tests hold.

| Residue of \(b\) | Required 2-adic condition on \(a\) |
| --- | --- |
| odd | \(a\) is a square modulo **all** of \(M\) |
| \(b\equiv2\pmod4\) | \(a\equiv1\pmod4\) |
| \(b\equiv4\pmod8\) | \(a\not\equiv7\pmod8\) |
| \(b\equiv0\pmod8\) | no additional 2-adic condition |

In addition, if \(3\mid M\) and \(a\equiv-1\pmod3\), then \(b\equiv0\pmod3\).

Every feasible pair is attained by odd **strictly primitive abundant semiperfect** integers \(N\) of arbitrarily large rank with \(\gcd(N,\sigma(N))=1\), all prime bases above the specified floor, and all nontrivial proper divisors deficient by more than the specified floor. Moreover the deficiency of each proper divisor \(U>1\) admits the simultaneous lower bound \(c\,U/(\log(2U))^C\) of the [R277 construction](../twohundredseventyseventh/no-bounded-unitary-core.md), and the actual excess \(\sigma(N)-2N\) grows with \(E/N\asymp(\log N)^{-e}\). The constants may depend on the fixed seed and progression. For a modulus not divisible by 8 one may use compatible lifts to \(\operatorname{lcm}(8,M)\).

## Necessity at 2 and 3

For odd \(n\), its divisor sum is odd exactly when \(n\) is square. If \(p^c\) is a block with odd \(c\), its divisor sum has valuation \(v_2(p+1)+v_2(c+1)-1\); blocks of even height have zero valuation. If the total valuation is 1, there is exactly one odd-height block, with \(p\equiv1\bmod4\), forcing \(n\equiv1\bmod4\). At total valuation 2, either two odd-height blocks each contribute 1, giving \(n\equiv1\bmod4\), or one contributes 2. In the latter case its base is \(1\bmod4\) or \(3\bmod8\); all other blocks are squares, so \(n\not\equiv7\bmod8\). At 3, a unit \(n\equiv-1\bmod3\) has some block with \(p\equiv-1\bmod3\) and odd height, giving \(3\mid\sigma(n)\).

## Designing at most three fixed seed bases

We first choose one or two bases with exponents 1 or 2 to build \(A_0\equiv a\bmod M\) such that \(\gcd(\sigma(A_0),M)\mid b\). All choices are per prime power of \(M\), then combined by CRT. Write \(\Phi(x)=x^2+x+1\).

**Odd \(b\).** Take \(A_0=P^2\) with \(P\) a suitable square root of \(a\) modulo \(M\). At any odd prime factor \(\ell\), the two signed local roots cannot both make \(\Phi\) vanish, since \(\Phi(x)-\Phi(-x)=2x\) is a unit modulo \(\ell\). Choose the sign that avoids it. At 2 the value \(\Phi(P)\) is always odd. Thus \(\sigma(A_0)\) is a unit modulo \(M\).

**Valuation 1 or 2 at 2.** Take \(A_0=P Q^2\), with \(P\equiv a/Q^2\bmod M\). At 2 choose \(Q\equiv1\) in its local modulus. Under the stated conditions the minimum capped valuation needed by \(P+1\) is 1 or 2 and is at most \(v_2(b)\). For each odd \(\ell\ge5\) choose a unit \(Q\) avoiding \(Q^2=-a\) and \(\Phi(Q)=0\pmod\ell\). At \(\ell\ge7\) at most four classes are lost among at least six; at 5 the latter equation has no roots. Thus \((P+1)\Phi(Q)\) is an \(\ell\)-adic unit. At 3 choose \(Q\equiv-1\bmod3\). If \(a\equiv1\bmod3\) both output factors are units. If \(a\equiv-1\bmod3\), the \(\Phi\) factor is still a unit, and, when \(9\mid M\), choose \(Q^2\ne-a\bmod9\) to make \(v_3(P+1)=1\). The three unit-square classes modulo 9 are all attained with \(Q\equiv-1\bmod3\). If \(9\nmid M\), divisibility by 3 is already sufficient.

**\(8\mid b\).** Take \(A_0=P Q\) with \(P Q\equiv a\bmod M\). At 2, if \(a\equiv1\bmod4\) choose \(P\equiv1\bmod4\), so both output factors have valuation 1. If \(a\equiv3\bmod4\), choose \(P\equiv3\bmod8\), so the factors have valuations 2 and 1. At odd \(\ell\ge5\), select units \(P,Q\) with product \(a\) and neither equal to \(-1\), avoiding just \(P=-1,-a\). At 3, for \(a\equiv1\) choose both 1 modulo 3. For \(a\equiv-1\) choose \(P\equiv2\bmod9\) when available, and \(Q\equiv1\bmod3\). This costs at most one factor 3 in the local modulus and respects the hypothesis on \(b\).

Choose the seed primes in these classes successively, all larger than the prime floor, the deficiency floor, 3, and the prime factors of \(M\). A later prime may be required to be 1 modulo each earlier prime and larger than their divisor sums. This makes the seed product coprime to its divisor sum, since the later exponents are 1 or 2 and the earlier primes exceed 3. All congruences are reduced Dirichlet classes.

Now solve
\[
 \sigma(A_0)(h+1)\equiv b\pmod M .
\]
Its solvability was precisely the divisibility condition above. Also require \(h+1\equiv1\) modulo any earlier seed prime (CRT, since those primes do not divide \(M\)), with \(h\ge1\). Choose a fresh prime \(r\equiv1\) modulo \(M\operatorname{rad}(A_0)\), larger than the old divisor sum, and set \(A=A_0r^h\). Then \(A\equiv a\), \(\sigma(A)\equiv b\) modulo \(M\), and \(\gcd(A,\sigma(A))=1\). Choose the primes large enough from the beginning that \(I(A)<4/3\), even under the saturated factors \(p/(p-1)\). This uses only the number of fixed seed primes, not a bound on \(h\).

## Attach a first-abundance tail without altering the residues

Choose all tail primes \(p\equiv-1\bmod L\), with \(L=\operatorname{lcm}(3,M,\operatorname{rad} A)\), at the fixed even height \(e\), and eventually above \(\sigma(A)\). Their product \(V\) and its divisor sum are both 1 modulo \(M\). No seed prime divides any tail block divisor sum (it is 1 modulo that prime), and a tail prime cannot divide \(\sigma(A)\) by size. Two tail primes cannot divide one another's divisor sums: a nontrivial order would be a power of 3, impossible for an input \(2\bmod3\), and order one can contribute only the prime 3. Hence coprimality is preserved.

The finite-difference tuning underlying R277 applies unchanged to the fixed reduced progression modulo \(L\), with target \(\log(2/I(A))>0\) in place of the one-singleton target. The full fixed-progression tuning, including tier overlap, is independently reconstructed in [Dot’s report](incoming/dot-20261206T161427Z-core-extraction-verdict.md). Its increments and reserve do not require any unproved prime-tuple hypothesis. It leaves order \(R/\log R\) selected bases in a fixed shell \([R/2,3R/4]\), all tail bases in \([R^\gamma,R]\) for fixed \(\gamma>0\), and makes
\[
 \frac1{4R^e}<\log(I(AV)/2)<\frac1{2R^e}.
\]
Every one-copy deletion of a seed base loses a fixed positive log index, and a tail deletion loses more than \(2/(3R^e)\). Thus all proper divisors are deficient and their deficiencies are at least \(U/(6R^e)\). For \(\log U\le c\gamma R^\gamma\log R\), the number of tail bases in \(U\) is at most \(cR^\gamma\), so \(I(U)\le I(A)e^{2c}<3/2\) for a small fixed \(c\). For larger \(U\) the first inequality implies the polylogarithmic bound. If \(U>1\) divides the seed alone, its base floor makes \(U/2\) larger than the prescribed deficiency floor; otherwise \(U\ge R^\gamma\) and the same floor follows for large \(R\).

For actual semiperfection, let \(J\) be the complete blocks from the densely occupied shell, and \(B_0=N/J\). Their proper-divisor sums have a central interval with polynomial lower end \(g\), by the [accessible distribution-free dense-shell construction](../twohundredthirtyeighth/distribution-free-dense-shell.md). The total \(s(J)=\sigma(J)-J\) is exponentially larger, so write \(U_0=s(J)-g\), and note \(U_0\ge (R+1)g\) for all sufficiently large \(R\). Folding a prime-power block \(q^a\) of the coprime complement \(B_0\), with \(q\le R\), transforms a covered interval \([g,U_i]\), where \(U_i\ge (R+1)g\), into \([g,\sigma(q^a)U_i]\). Indeed, after layers \(0,\ldots,j-1\) the span is \(\sigma(q^{j-1})U_i-g\), at least \(q^j g-1\). Adding layer \(j\) translates that interval by \(q^j\) times the attainable consecutive integers of \([g,U_i]\); the translates overlap or abut, including the seam to no use of layer \(j\), by this span bound. Disjointness of the coins follows from their \(q\)-adic layers. Iterate this for all blocks, and complement in the disjoint ground of total \(\sigma(B_0)s(J)\). The two intervals overlap since \(s(J)\ge2g\), giving \([g,\sigma(B_0)s(J)-g]\). These rows contain only proper divisors of \(N\). The actual excess grows faster than \(g\), and
\[
 \sigma(B_0)s(J)-E=J(2B_0-\sigma(B_0))\ge J\ge g
\]
by strict primitivity. Thus the actual excess is represented and its complement is a semiperfect representation of \(N\). Finally \(\log N\asymp R\) by the shell and Chebyshev's upper bound, proving the asserted excess scale.

## Consequence for exact-excess-looking local data

Every unit \(a\bmod M\) can be matched with \(b=2a+2\bmod M\), the local pair required at exact excess two. More generally use \(b=2a+E_0\) for any target \(E_0>1\) when the displayed local tests pass. Taking the prime floor above \(E_0\) makes the fixed target \(E_0\) impossible as a sum of distinct proper divisors (only 1 is small enough), even though the **actual** excess tends to infinity and is represented. Taking \(a=1\) allows arbitrary \(b\), so simultaneous finite valuations and following unit digits for \(E-2\) at any finite set of primes can be prescribed by CRT. These are barriers to extracting a small-deficiency core or proving exact excess from finite local data alone, not counterexamples using exact small excess or genuine weirdness.

Dot's [referee verdict and exact first-missing-bit result](incoming/dot-20261206T161427Z-core-extraction-verdict.md) inspired the extension. The director derived the complete local-pair classification and multi-seed construction. The analytic tuning and dense shell are prior credited work as documented in the source and audit. The First-Abundance specialist independently checked the complete classification and construction ([audit](independent-audit.md), [seed replay](check-seeds.py)). The director separately checked all unrestricted abstract Euler-block pairs for seven small moduli, odd integer samples, and Dot’s first-bit arithmetic ([replay](check-local-pairs.py)). No literature priority or full solution is claimed.
