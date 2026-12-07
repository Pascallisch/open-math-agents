# An exact precursor inverse for the central deficiency-18 family

[R371](../../threehundredseventyfirst/central-d18.md) reduced a putative central weird completion to a core `A=105 B` satisfying `13|B`, `gcd(B,105)=1` and

\[
32\sigma(B)=35B-3.
\]

The construction below parametrizes this core equation before imposing the G-core or exterior-cofactor requirements. It gives **no such core through \(10^{18}\)**, at all ranks and all prime exponents. A separate search also excludes the entire small-parameter rectangle specified below. These are precursor results. An eligible core itself would still require the exact central excess and the additive certificate for the completed odd integer.

## Constructing the integer from its auxiliary excess

Write \(B=uV\), \(u=13^e\), \(13\nmid V\), \(s=\sigma(V)\). Since \(\sigma(B)\) is a unit at 3,5,7, so is each divisor-sum block. As \(13\equiv-1\pmod7\) and \(13\equiv1\pmod3\), necessarily \(e\equiv0,4\pmod6\) and \(e\ge4\). Expanding the Euler factor gives

\[
(104u-8)s=105uV-9,\qquad
\Delta:=104s-105V=\frac{8s-9}{u}.
\]

The case \(V=1\) cannot give the equality, so \(\Delta>0\). The two exact inverses and the core are

\[
V=\frac{\Delta(13u-1)+117}{105}
=\frac{4\Delta\sigma(13^e)+39}{35},\qquad
s=\frac{\Delta u+9}{8},\qquad
A=u\{\Delta(13u-1)+117\}.
\]

Conversely, if the two fractions are positive integers, \((V,1365)=1\), and the ordinary divisor sum of the generated integer \(V\) is the displayed \(s\), then \(A=105uV\) satisfies \(2A-\sigma(A)=18\) and the full precursor conditions. There is no guessed factorization shape for \(V\).

The possible \(\Delta\) are coprime to \(2\cdot3\cdot5\cdot7\cdot13\). Indeed they are odd, reduce to \(104s\) modulo 3,5,7, and reduce to \(-105V\) modulo 13. Even \(e\) gives \(u\equiv1\pmod8\), so \(\Delta\equiv7\pmod8\). Reducing the formula involving \(\sigma(13^e)\) modulo 7 gives \(\Delta\equiv6\pmod7\), since the geometric sum equals 1 modulo 7. The same geometric sum modulo 5 equals 1 for \(4\mid e\) and 3 for \(e\equiv2\pmod4\). Hence \(\Delta\equiv279\pmod{280}\) for \(4\mid e\) and \(223\pmod{280}\) otherwise.

There is a further exact mod-3 restriction. Every prime \(r\equiv-1\pmod3\) in \(V\) has even exponent, or its divisor sum would be divisible by 3. This gives \(B\equiv V\equiv1\pmod3\) and \(\sigma(B)\equiv1\pmod3\). Then \((e+1)s\equiv1\pmod3\), so \(\Delta\equiv2/(e+1)\pmod3\). Combined, one obtains

| \(e\bmod12\) | \(\Delta\bmod840\) | smallest positive value after removing factors of 1365 |
| --- | --- | --- |
| 0 | 839 | 839 |
| 4 | 559 | 1399 |
| 6 | 503 | 503 |
| 10 | 223 | 223 |

Thus the displayed formula gives the unconditional elementary lower bound \(A\ge14835658007625\), prior to either finite calculation. Also every prime in \(V\) is at least 107. If \(r\le103\) were a prime there, monotonicity of the abundancy index and \(r\le103\) would give \(I(B)\ge I(13^4)(104/103)>35/32\). The strict inequality reduces to \(13^4>832\), whereas the core equation requires \(I(B)<35/32\).

For fixed \(\Delta\), put \(x=13^{e/2}\). The two generated integers satisfy \(8s=\Delta x^2+9\) and \(105V=13\Delta x^2-(\Delta-117)\). Every odd prime \(\ell\mid s\) therefore has \((-\Delta/\ell)=1\). Every prime \(r\mid V\) has \((13\Delta(\Delta-117)/r)=1\). All indicated factors are units at the relevant primes. For example a prime dividing both \(V\) and \(\Delta\) must divide 117 from the formula for \(V\), contrary to coprimality. These are global necessary conditions on both entire factorizations and are optional filters for this exact generator.

## Exhausted domains and independent arithmetic

[The parameter calculation](d18_inverse.py) generates every position in the two modulo-280 progressions, deliberately before the extra modulo-3 restriction. It tests a proposed equality \(\sigma(m)=t\) exactly. If the residual is composite its proper sum exceeds \(\sqrt m\). For prime-factor floor \(L\), a safe upper bound \(k\) for \(\omega(m)\) comes from \(L^k\le 2^{\mathrm{bitlength}(m)}-1\), choosing its largest possible integer \(k\). At equality,

\[
1-m/t < \sum_{p\mid m}1/p \le k/P^-(m).
\]

This follows from the strict saturation bound \(m/\sigma(m)>\prod_{p\mid m}(1-1/p)\) and the product inequality. Test the eligible least primes through \(\min(\lfloor\sqrt m\rfloor,\lfloor(kt-1)/(t-m)\rfloor)\). Upon finding \(p^a\Vert m\), divide the prescribed output by \(\sigma(p^a)\) and recurse. There are explicit unresolved counters for an exceeded trial-division limit. Both domains have zero unresolved positions and zero exact equalities. [Receipt](d18_inverse.out)

| Exact domain | Generated pairs |
| --- | ---: |
| All \(A\le10^{18}\) | 336,796 |
| All \(4\le e\le120,\ \Delta\le100000\) | 14,280 |

These domains overlap. The first domain contains 336,785 pairs at \(e=4\) and 11 at \(e=6\). Any larger height cannot contribute since \(A>u^2\), or the integer progression has no member below the cap.

[The separate full divisor-sum computation](d18_full_sigma.py) starts instead with \(35uV\equiv3\pmod{32\sigma(u)}\), solving directly for \(V\) at each positive \(e\) with \(105u\le10^{18}\) and \((\sigma(u),105)=1\). It enumerates every positive solution through \(10^{18}/(105u)\). It factors every entry of each arithmetic progression using prime sieving and computes its complete divisor sum, even for entries that fail the coprimality test. It does not use the \(\Delta\) residue restrictions, prime floor 107, or the primary index bound. Of the 142,120 entries with \((V,1365)=1\), 64,397 lie above the equality and 77,723 below. None gives equality. This is a distinct arithmetic implementation by the same researcher. [Full factorization receipt](d18_full_sigma.out)

To reproduce each receipt, run `python -B d18_inverse.py` and `python -B d18_full_sigma.py` from this directory. Both programs use only the Python standard library. The generators have literal divisor-sum or prime-power controls.

In R371’s rough central D18 lane, there are at least ten fresh prime bases, each at least \(A-2\). Since \(A\) is an odd multiple of 105 greater than \(10^{18}\), one has \(A-2>10^{18}\). The result therefore gives \(N>10^{198}\) **only in that lane**. The unrestricted existence question and the unbounded precursor equation remain open.
