# R375 — fixed-parity shadows and initially unknown common prime orders

Consider the [E942 construction](../threehundredseventysecond/adjacent-minimum-two-targets.md#exact-arithmetic-for-the-new-second-target)
\[
                 104\sigma(Q)=105Q+157 .
\]
The allowable bases are 317, optionally 631, and primes above 942.
The exponent at 317 is even and at least four. Write \(L=105/104\).
The cofactor \(Q\) has more than one prime base, and R373 gives
\((\sigma(Q),105\cdot157)=1\).

## The four-integer reduction

Let \(H<Q\) be a fixed divisor containing the squarefree parity kernel
of \(Q\), with the same exponent parity on every prime and with
\(317\mid H\). Put \(e_q=v_q(Q)\) and \(h_q=v_q(H)\) including
\(h_q=0\) on fresh bases. Assume a single odd prime \(v\), not initially
given, satisfies
\[
     e_q\equiv h_q\bmod(v-1),\qquad
     e_q>h_q\ \Longrightarrow\ v\mid(e_q+1) .
\]
The unraised blocks are arbitrary. On a fresh base \(q\), the hypothesis
means \(e_q=v-1\bmod v(v-1)\), a progression, not a requirement that
\(e_q+1\) be a pure power of \(v\). The raised old blocks can have
different starting exponents \(h_q\) and arbitrary allowable heights.

For \(q\not\equiv0,1\bmod v\), Fermat and the geometric-sum quotient
give \(\sigma(q^{e_q})\equiv\sigma(q^{h_q})\bmod v\). When \(q\equiv1\),
an unchanged sum keeps its value, and a changed sum is zero modulo \(v\).
When \(q=v\), both sums are 1 modulo \(v\), also if \(h_q=0\).
Multiplying the local statements gives
\(\sigma(Q)\equiv0\) or \(\sigma(H)\bmod v\). Moreover
\(Q\equiv H\bmod v\) unless \(v\) is itself a fresh base, when
\(Q\equiv0\bmod v\) and \(v\nmid H\). Consequently:

| Case | One of these integers is divisible by \(v\) |
|---|---|
| \(v\) is not a fresh base | \(105H+157,\ 105H+157-104\sigma(H)\) |
| \(v\) is itself a fresh base | \(157,\ 104\sigma(H)-157\) |

All four are nonzero. For strict positivity of the second, for each
\(p^e\Vert Q\) the exact one-exponent deletion gives
\[
 I(Q/p)=L+\frac{157/104-\sigma(Q/p^e)}{Q}<L .
\]
Here the cofactor \(Q/p^e\) has another prime base, necessarily above 157.
Every proper divisor of \(Q\) lies inside some \(Q/p\); monotonicity
gives \(I(H)<L\). The last integer \(104\sigma(H)-157\) is odd.
The case \(H=Q\) is an exact direct check, not a restriction on a
nonexistent fresh prime. The modular four-integer calculation in fact
works with arbitrary \((A,B,C)\) replacing \((104,105,157)\), when
the resulting four integers are nonzero. The positivity argument
holds more generally when every deletion cofactor has
\(\sigma(Q/p^e)>C/A\).

## Rank-free control of the initial fresh bases

The parity condition fixes the squarefree kernel \(R\) of \(Q\) from
\(H\). R373 proved that every odd prime of \(\sigma(Q)\) must split
for \(-16485R\). On every fresh \(q\), the cyclotomic value
\(\Phi_v(q)\) divides the block divisor sum, so has no inert odd prime
divisor for this discriminant. For each fixed possible \(v\), apply the
[earlier dimension-\(3/2\) input sieve](../hundredseventh/thin-cyclotomic-inputs.md)
to \(q\) and \(\Phi_v(q)\). The inert primes in the class
\(1\bmod v\) occupy half that class: in the Chinese remainder
theorem choose one of \(3,5,7,157\) different from \(v\), which is
a ramified factor of odd valuation independent of \(R\), and switch the
quadratic character there. Primes dividing the modulus or \(2v\) are
a finite exemption for the sieve. In particular \(q=v\) can be
retained directly as a possible finite input; it is never divided out
in the modular argument. Thus the upper set of eligible fresh bases
has a convergent sum of reciprocals, as it is a finite union of the
fixed-order sieve sets and a finite exemption set. Its saturated
log-index tail \(\sum_{q>Y}-\log(1-1/q)\) tends to zero.

There is a uniform abundance gap over the **unknown exponents** on
any fixed partial support \(S\) containing the bases of \(H\).
For a prime \(p\in S\), allow any positive finite exponent with
\(3\nmid\sigma(p^e)\), and add the saturation limit \(p/(p-1)\).
These block-index sets are compact and every member has
\(3\)-adic valuation nonpositive. Every product over \(S\)
is thus different from \(L\), whose valuation is \(1\). The product
set is compact, so the distance \(\delta_S\) from \(L\) is positive.
It is computable: keep allowed exponents below \(M\) individually
and enclose the remaining ones in
\([I(p^M),p/(p-1)]\). All boxes eventually separate from \(L\);
if not, true block products from the boxes lie arbitrarily close
to \(L\) as their widths vanish. The high slot always contains
allowed finite exponents (e.g. an even exponent divisible by 6).
This would contradict the compact separation.

If a candidate has a next fresh prime after \(S\), its full-block
prefix on \(S\) is a proper divisor, hence has index at most
\(L-\min(\delta_S,L/2)\). Choose \(Y_S\) so the saturated
log-index tail beyond \(Y_S\) is less than
\(\log(L/(L-\min(\delta_S,L/2)))\). Then a continuation in which
all remaining primes exceed \(Y_S\) cannot attain \(L\).
The next fresh prime is therefore bounded independently of its fixed
prefix's unknown heights and of how many further primes are used.
Induction through the finitely many choices of next base proves a
finite set of choices for each fixed number of initial fresh primes.

This argument neither bounds the total rank nor handles unrelated
orders with no shared \(v\), or varying \(H\) uniformly. Infinite
subproducts of the convergent saturated tail are not finite rational
products; the 3-adic exclusion for a fixed support cannot be applied
to them. No unrestricted nonexistence statement or witness follows.

## Transfer to the general adjacent second target

In the R373 general second target the equation is
\((a-1)\sigma(Q)=aQ+c\), with \(c=(3a-1)/2\), least prime
\(3a+2\), and \(a>3\). Its rank exceeds one because a single
block at the least prime has saturated index less than
\(a/(a-1)\). Also \(c/(a-1)<2\), so every proper divisor is
below the target ratio by the same one-exponent deletion.
The four-integer reduction transfers directly. The compact
separation argument works with any prime \(\ell\mid a\),
because R373 proves \(\gcd(a,\sigma(Q))=1\) while all its
base primes exceed \(\ell\). The completed or saturated
block indexes have \(\ell\)-adic valuation nonpositive,
in contrast to \(a/(a-1)\).

The sieve and next-base conclusion transfer for those possible
\(v\) at which the norm character of \(-acR\) is nontrivial on
the classes \(1\bmod v\). Equivalently the quadratic character's
conductor does not divide \(v\). In that case its kernel splits
the indicated classes evenly, giving the same half-dimension.
If the conductor divides \(v\) that lane cannot use this sieve.
All possible \(v\) in the E942 specialization satisfy the
nontriviality condition by its fixed conductor factors.

## Explicit example

Use \(H=317^4\cdot1171\), one of the prior local kernel profiles.
For \(v\) not fresh the possible odd prime list is
\[
                3,\quad 278363,\quad 1029767,\quad155200550015339.
\]
For \(v\) fresh, the formal list is \(3,47,157,2918971213637\).
The first three are below the support floor, leaving only
\(2918971213637\), which would itself have to be a base of \(Q\).
For \(v=3\), if 317's exponent increases it is \(2\bmod3\), already
forbidden by the factor 7 in \(\Phi_3(317)\). If 1171's exponent
increases, its divisor sum is divisible by 3 since \(1171\equiv1\bmod3\).
Both old blocks remain fixed, and every new base must be \(2\bmod3\)
with exponent \(2\bmod6\). This is a local reduction, not evidence
that any of the surviving values extends to an equality.

Team Nonexistence independently checked the modular proof, the four
nonvanishing cases, the conductor condition, compact separation and
the exact scope. The sieve antecedents remain credited in R107;
the new deductions are the mixed shifted-height reduction and the
height-uniform iteration.
