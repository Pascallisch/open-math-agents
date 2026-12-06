# Paired character gates for odd weird numbers at excess four

Suppose \(N\) is an odd weird integer with \(\sigma(N)-2N=4\). The [low-excess pair test](../twohundredtwentyfirst/first-abundance-low-excess-pair-seed.md) shows \(3\nmid N\): a subset of distinct odd proper divisors sums to four exactly when it can use \(1+3\). Conversely a 3-free odd integer with this exact excess is weird. Write \(N=q^a x^2\) with \(q\nmid x\), where \(q^a\) is the unique odd-exponent prime block and \(m=(a+1)/2\) is odd. The existence of precisely one such block follows from \(v_2(\sigma(N))=1\); indeed its base and exponent are one modulo four. The mathematics here does not assume that this block dominates \(x^2\).

The [signed character gate](../twohundredtwentysecond/core-character-gate.md) gives \(q\equiv1,13\pmod{16}\). In addition \(q\equiv1\pmod3\): otherwise three divides \(q+1\) and \(\sigma(N)\), whereas \(N\equiv-1\pmod3\) would give \(\sigma(N)=2N+4\equiv2\pmod3\). Thus \(q\equiv1,13\pmod{48}\) and \(N\equiv1\pmod3\).

## Independent restrictions from the two odd factors

For every odd divisor \(d\mid m\), put \(A_d=1+q+\cdots+q^{d-1}\) and \(B_d=(q^d+1)/2\). Both odd integers divide \(\sigma(q^a)\); indeed \(A_d\mid A_m\), \(B_d\mid B_m\), and \(\sigma(q^a)=2A_mB_m\). For any odd prime \(\ell\mid\sigma(N)\) we have \(q^a x^2\equiv-2\pmod\ell\), so \((-2q/\ell)=1\). This uses that \(a\) is odd and \(q\) is a unit at \(\ell\).

- If \(\ell\mid A_d\), then \(q^d\equiv1\), so \(q\) is a square modulo \(\ell\). This gives \((-2/\ell)=1\), and consequently \(A_d\equiv1\) or \(3\pmod8\).
- If \(\ell\mid B_d\), then \((-q)^d\equiv1\) and \(-q\) is a square modulo \(\ell\). This gives \((2/\ell)=1\), and consequently \(B_d\equiv1\) or \(7\pmod8\).

These conclusions include primes dividing \(d\), since the odd-order arguments do not require primitive order. In the class \(q\equiv1\pmod{16}\), the first test requires every divisor \(d\mid m\) to be one or three modulo eight. In the class \(q\equiv13\pmod{16}\), the first test gives \(A_d\equiv3d-2\pmod8\), so \(d\equiv1\) or \(7\pmod8\). But \(d\equiv3\pmod4\) would give \(q^d\equiv5\pmod{16}\) and \(B_d\equiv3\pmod8\), excluded by the second test. Thus **every prime divisor of \(m\) is one modulo eight** in this second class. In particular \(a=1\) or \(a\ge33\). For the first class every prime divisor of \(m\) is one or three modulo eight; if \(3\nmid m\), then any \(m>1\) gives \(a\ge21\).

## The size of the odd block relative to the cofactor

Let \(\delta=2x^2-\sigma(x^2)\) and \(L=2x^2-q\delta\). The exact equation is
\[
L\sigma(q^a)=2x^2+4q.
\]
It follows by multiplying the exact divisor-sum equation by \(q-1\). Thus \(L\) is a positive odd integer. Also \(\delta>0\): otherwise \(L\ge2x^2\) and \(\sigma(q^a)\ge q+1\) would contradict the identity since \(x^2>2\); the case \(x=1\) is an odd prime power and deficient.

When \(3\nmid m\), \(\sigma(q^a)\) is a unit modulo three. Because \(3\mid\sigma(N)\), we get \(3\mid\sigma(x^2)\), \(\delta\equiv2\pmod3\), and \(3\mid L\). There is then an even-exponent block at a prime \(p\equiv1\pmod3\) with exponent \(2\pmod6\). Meanwhile the exact identity gives \(L A_m B_m=x^2+2q\equiv3\pmod8\). This gives the following table. Constants in the last column refer to \(a>1\) and \(3\nmid m\) only.

| \(q\bmod16\) | \(m\bmod8\) | \(L\bmod8\) | Consequent lower bound for \(L\) |
| --- | --- | --- | --- |
| 1 | 1 | 3 | 3 |
| 1 | 3 | 1 | 9 |
| 13 | 1 | 5 | 21 |

For \(a\ge3\) the identity gives \(x^2>(L/2)q^a\), since \(\tfrac{L}{2}(1+\cdots+q^{a-1})>2q\) already for \(L\ge1\). In particular, at \(q\equiv13\pmod{16}\), either \(a=1\) or **\(x^2>(21/2)q^a\)** and \(a\ge33\).

For \(a=1\), set \(b=(q+1)/2\); then \(b\delta=x^2-2\). The two possible residues of \(b\) are one and seven modulo eight, and \(\delta\equiv2\pmod3\), since \(\sigma(q)=q+1\) is a 3-unit. Thus \(\delta\ge23\) when \(q\equiv1\pmod{16}\), and \(\delta\ge17\) when \(q\equiv13\pmod{16}\). In these cases \(q=(2x^2-4)/\delta-1\), so the singleton block is also strictly smaller than its square cofactor.

The only branch that can contain a dominant odd block is therefore \(q\equiv1\pmod{48}\), \(3\mid m\), and \(a>1\). The earlier [dominant block theorem](../literature/dominant-excess-four.md) already gives stronger information within its own branch. The paired factors above describe the complementary, potentially non-dominant classes without making that assumption.

## All-rank counting consequences

For every odd prime \(\ell\equiv3,5\pmod8\), a possible prime base \(q\) avoids the residue \(-1\pmod\ell\), by the test on \(q+1\). Sieve integers \(q\le X\) also avoiding zero modulo each small odd prime, with the primes below the sieve level counted separately. Each prime excludes one class, and half the primes exclude one additional class. Mertens in the fixed progressions modulo eight and a fixed-dimensional Selberg upper-bound sieve at \(z=X^{1/u}\) for fixed sufficiently large \(u\) give \(O(X/(\log X)^{3/2})\) possible bases, simultaneously over all exponents and cofactor ranks. In particular their reciprocal sum converges. This is not a bound on the number of possible full integers \(N\).

Separately, possible integer lengths \(m\le Y\) number \(O(Y/(\log Y)^{1/2})\) in the \(q\equiv1\pmod{16}\) branch, and \(O(Y/(\log Y)^{3/4})\) in the \(q\equiv13\pmod{16}\) branch. For these two bounds, sieve out divisibility by primes in the forbidden classes modulo eight, of density one half and three quarters, respectively. The sieve level exceptions for the prime-base result contribute \(O(z)\), smaller than the stated bound. This uses the same standard upper-bound sieve as the earlier dominant-case studies, but the exclusion classes here require neither dominance nor a bound on the multiplier.

The director derived the paired-factor, size and counting restrictions; Team Nonexistence independently checked the characters, congruences, multiplier bounds and sieve dimensions. The first-abundance specialist independently developed the low-excess seed used here. These necessary conditions do not eliminate all non-dominant cases or give an odd weird example.
