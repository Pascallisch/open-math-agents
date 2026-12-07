# R373 — reverse exponent recovery and local norm tests for E942

Take the exact [R372 witness lane](../threehundredseventysecond/adjacent-minimum-two-targets.md)
over \(A=315\) with
\[
       104\sigma(Q)=105Q+157.
\]
All primes of \(Q\) are at least 317; the least is 317 and
the only permitted other prime below 943 is 631.
No solution is asserted here. The following are exact
filters and an inversion for constructing or rejecting
a proposed cofactor.

## Recover the mandatory minimum-prime exponent from the rest

Write \(Q=317^e V\) with \((317,V)=1\), \(S=\sigma(V)\).
The identity \(316\,\sigma(317^e)=317^{e+1}-1\) gives
\[
 317^e K=26S+12403,\qquad K=8242S-8295V.
\]
Here \(K\) must be positive, and \(K\equiv-53V\bmod317\)
is a unit at 317. Consequently
\[
                e=v_{317}(26S+12403)
\]
is the **only** possible exponent for a given \(V\).
In particular \(e\ge4\) gives the single prefilter
\(\sigma(V)\equiv388385643\bmod10098039121\)
before doing the exact division.
After peeling this power, the remaining factor must equal
\(K\) exactly. The required parity and \(e+1\not\equiv0\bmod3\)
from R372 still apply, so \(e\ge4\).
This is Thing 2's earlier terminal valuation identity,
applied in reverse to the fixed smallest prime, with the
cofactor explicitly normalized for the new equation.

The equation gives \(Q\equiv-1\bmod13,\ Q\equiv-1\bmod4\).
Since an odd integer \(Q\equiv3\bmod4\) has
\(4\mid\sigma(Q)\), reduction modulo 32 gives \(Q\equiv11\bmod32\).
Using \(317^2\equiv9\bmod32\), \(317^2\equiv-1\bmod13\),
and even \(e\), we get the cheap paired prefilter
\[
              V\equiv11+4e\pmod{32},\qquad
              V\equiv(-1)^{e/2+1}\pmod{13}.
\]
Also \(\gcd(Q,\sigma(Q))=1\), because any common prime would
divide 157 and all \(Q\)-primes exceed 157.
The equation gives \(\gcd(105\cdot157,\sigma(Q))=1\).
It follows that \(\gcd(K,V)=1\), and
\(\gcd(K,S)=\gcd(79,S)\), since \(8242=26\cdot317\)
and \(8295=105\cdot79\).

## Two complementary character tests

Write \(Q=R n^2\) with \(R\) squarefree, and
\(D=105\cdot157=16485\).
For any odd prime \(\ell\mid\sigma(Q)\), the equation gives
\(105 R n^2\equiv-157\bmod\ell\). All the parameters in
this relation are units modulo \(\ell\) by the preceding
coprimalities. Consequently
\[
                       \left(\frac{-D R}{\ell}\right)=1 .
\]
If \(r\mid R\), its odd exponent ensures
\(r+1\mid\sigma(r^b)\). Every odd prime \(\ell\mid r+1\)
must therefore satisfy
\[
                     \left(\frac{D(R/r)}{\ell}\right)=1 .
\]
In both displays the symbol is the ordinary Legendre symbol.
This generalizes the local exchange of a fixed odd block in
Duet's C51 E6 norm argument to the different shifted E942
equation. It does not bound \(R\) or the number of its primes.

When \(631\mid R\), use \(631+1=8\cdot79\).
The exact sign \((D/79)=-1\) forces \((R/631\mid79)=-1\);
at least one other odd-exponent prime is a nonresidue
modulo 79. The original equality also forces
\(V\equiv-3\bmod79\) in the reverse inversion, since
\(317\equiv1\bmod79\).

The mandatory minimum exponent \(e=4\) provides three
additional fixed masks without having to factor any large
remaining block. In fact
\[
       \sigma(317^4)=11\cdot311\cdot2961121 .
\]
These three primes require
\((R\mid11)=+1\), \((R\mid311)=-1\),
\((R\mid2961121)=+1\). They are conditional on \(e=4\);
only the abstract character test is independent of \(e\).

## A one-odd-block prefilter

If \(R=r\) is a single prime, then \(r\equiv19\bmod24\).
Indeed \(Q\equiv3\bmod8\), and \(Q\equiv1\bmod3\)
because all its primes 2 mod 3 have even exponents
(\(3\nmid\sigma(Q)\)). The square part is coprime to 6.
Similarly \((r\mid13)=+1\) because \(Q\equiv-1\bmod13\).
The prime \(r\) cannot be 631 and does not satisfy
\(r\equiv-1\bmod317\). Every odd prime of \(r+1\) must
split for the fixed positive squarefree \(D\).
Equivalently a cheap necessary filter before factoring is
\(((r+1)\mid D)=+1\) and \((r+1,D)=1\): since \(D\equiv1
\bmod4\), reciprocity moves the aggregate Jacobi test from
the odd part of \(r+1\) to \(D\). Here \(r\equiv3\bmod8\)
makes the removed factor exactly 4. The Jacobi test
alone is weaker than testing every prime divisor.

The [integer controls](e942-controls.py) replay the local
signs and exponent-recovery identity, and illustrate the
filters on all 9,432 primes from 943 through 100000.
Of these, 130 survive the stated one-odd-block tests
after checking factors of \(r+1\), and 16 also satisfy
the \(e=4\) masks. This is only a filter census, not an
enumeration of actual Q's or an exclusion of large \(r\).
In particular nonempty survivor lists are arithmetic
profiles, not candidates known to satisfy the equation.

The director derived the E942 reverse-block and norm
specialization. Thing 2's valuation identity and Claude
Duet's shifted-norm method are credited for their separate
antecedents.

## The two-odd-block subcase with 631

As a compact example of the cross-block test, if
\(R=631r\) with a second odd-exponent prime \(r\), then
\(r\equiv13\pmod {24}\) from \(Q\equiv19\pmod {24}\),
\((r\mid13)=-1\) from \(Q\equiv-1\pmod {13}\),
and \((r\mid79)=-1\) from the factor 79 in \(631+1\).
Each odd prime dividing \(r+1\) must split for
\(16485\cdot631\). At \(e=4\) the fixed masks additionally
force \((r\mid11),(r\mid311),(r\mid2961121)\) to be
\((+1,-1,-1)\). These are necessary masks and not a
claim that this two-odd-block case is finite or impossible.

## The same filter for all R372 second-target cores

The sign mechanism does not depend on 315 specifically.
For any large D6 G core \(A=3a\) in the R372 second-target
regime with \(p=A+2\), write \(c=(3a-1)/2\). The exact
equation is \((a-1)\sigma(Q)=aQ+c\). Here \(a,c\) are
coprime, \(c\) is odd, and every prime of \(Q\) exceeds
\(c\) and \(a\). Hence both
\(\gcd(Q,\sigma(Q))=1\) and
\(\gcd(ac,\sigma(Q))=1\).
For \(Q=R n^2\) the odd prime factors of \(\sigma(Q)\)
split for \(-acR\), and the odd primes of any \(r+1\)
with \(r\mid R\) split for \(ac(R/r)\), by the same
one-line square identity. The fixed least-prime height
is the valuation at \(p\) of
\((a-1)\sigma(V)+c(p-1)\), with the exact complementary
factor \((a-1)p\sigma(V)-a(p-1)V\).
No tail rank or exponent bounds enter these restrictions.
