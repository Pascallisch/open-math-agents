# R371 — deficiency twelve is absent; the first D18 central profiles narrow

## A restriction on all odd deficient multiples of 105

Let \(A\) be odd deficient with \(105\mid A\); no divisor
sumset hypothesis is needed in this paragraph.
Then \(4\mid\sigma(A)\). If \(v_2(\sigma(A))\le1\), every
prime congruent to 3 modulo 4 has even exponent in \(A\):
an odd exponent on such a prime makes the block sum
divisible by 4 by pairing consecutive powers. Thus both
\(3^2,7^2\) divide \(A\), and \(2205=3^2\cdot5\cdot7^2\)
divides \(A\). But \(\sigma(2205)=4446>4410\), contradicting
deficiency by monotonicity of the abundancy index.

In particular a large two-hole G core, for which \(6\mid D\),
has \(D=2A-\sigma(A)\equiv6\pmod{12}\). Raw deficiency 12
is **not a genuine remaining central case**. This also
follows in the G-core subclass from the stronger previous
\(16\mid\sigma(A)\) theorem in
[the reduced central-gap analysis](../nonexistence/reduced-central-gap.md).
The wider \(105\mid A\) argument here does not use that
subclass or its G starters.

## The first raw deficiency not closed by the divisible-deficiency argument

The first remaining formal raw deficiency is \(D=18\). If
\(9\mid A\), then \(18\mid2A\), so the
[central-gap theorem](../nonexistence/deficient-six-kernels.md)
already rules out this central excess. The rest of the note
therefore assumes \(3\parallel A\), with \(A\) a large
deficient two-hole G core of raw deficiency 18.

The [earlier G-starter theorem](../nonexistence/reduced-central-gap.md)
gives \(5\parallel A\) and one of \(315,1155,1365\)
dividing \(A\). Here 315 cannot divide. Moreover
\(\sigma(A)=2A-18\) has exactly one factor of 3,
and \(\sigma(5)=6\) supplies it. If 11 divides \(A\),
its exponent must be even because \(11\equiv-1\bmod3\)
and its geometric sum must be a unit modulo 3. But
\(\sigma(105\cdot11^2)=25536>25410\), so such an
exponent is impossible. Hence \(1365\mid A\).
If the exponent of 7 is at least two,
\(3\cdot5\cdot7^2\cdot13\) divides \(A\) and has
divisor sum \(19152>19110\), also impossible. We have
\[
 A=105B,\quad (B,105)=1,\quad 13\mid B,\quad
 32\sigma(B)=35B-3,\quad B\equiv1\pmod{32}.
\]

### At least two further core primes

Write \(u=13^e\), where \(e\ge1\).
If \(B=u\), direct summation gives raw deficiency \(2u+16\),
not 18. Suppose \(B=u R^f\) for a single distinct additional
prime \(R\), with \(f\ge1\). The exact equation reduces to
\[
 \big((105-R)u-8R\big)\sigma(R^{f-1})=u-1.
\]
This follows by multiplying \(32\sigma(B)=35B-3\)
by 3, and using \(R^f=(R-1)\sigma(R^{f-1})+1\).
The bracket must be in \([1,u-1]\), so \(R<105\) and
\((104-R)u\le8R-1\). Because \(R\) is odd prime this
gives \(u\le823\): only \(u=13,169\) need be considered.
For \(u=13\) the bracket \(1365-21R\) is a multiple of
21, impossible in \([1,12]\). For \(u=169\) the bracket
\(17745-177R\) lies in \([1,168]\) only at the composite
\(R=100\). The case of one further prime is excluded at
every height. Hence \(A\) has at least six distinct prime
divisors, including 3, 5, 7 and 13.

### Exact central signs and the mod-16 obstruction

Let \(Q\) be a fresh rough cofactor, \(P^-(Q)\ge A-2\),
and suppose \(N=AQ\) has actual central excess \(A-18<E<A\).
Then \(E=A-3\epsilon\) with \(\epsilon\in\{1,3,5\}\).
Putting \(a=A/3=35B\), the exact equation is
\[
    2(a-3)\sigma(Q)=a(2Q+1)-\epsilon .
\]
Since \(a-3=32\sigma(B)\), reduction in this modulus gives
\[
     3Q\equiv(\epsilon-3)/2\pmod{16\sigma(B)} .
\]
The middle target \(\epsilon=3\) is impossible because the
modulus is a multiple of 16 and \(Q\) is odd. The two other
targets require, respectively,
\[
  \begin{array}{c|c|c}
       E & 3Q \pmod{16\sigma(B)} & Q\bmod16\\ \hline
       A-3  & -1 & 5\\
       A-15 & +1 & 11
  \end{array}
\]
This refines the previous reduced \(D=3\) mod-8
square-cofactor obstruction. Neither \(Q\) can be square.
If \(Q=R v^2\) with \(R\) squarefree, then for every odd
prime \(\ell\mid\sigma(B)\), \(\ell\ne3\) because
\(32\sigma(B)=35B-3\) and \(3\nmid B\); the congruence gives
\((\pm3R/\ell)=+1\) with the sign from the middle column.
This is a necessary local test, not a contradiction by itself.

### A total rank consequence in the rough lane

Abundance requires
\(\sum_{s\mid Q,\ s\ \mathrm{prime}}1/s>9/A\) by the
saturated Euler product. At most nine rough outside primes
would give at most \(1/(A-2)+8/(A+2)<9/A\), since the
odd core \(A\) is composite and no two bases can use \(A-2\).
Thus \(Q\) uses at least ten distinct primes. Together with
the six-prime core result, a surviving rough central D18
candidate requires at least sixteen distinct prime factors
in total. The conclusion holds at arbitrary size and all
heights, but is confined to the D18 central-gap family.
It is not a lower bound on the rank of an unrestricted odd
weird number.

The older G starters, exact central localization and
mod-8 square-cofactor obstruction are credited to the
earlier project proofs. The director derived the wider
deficiency restriction, D18 core reduction and finite
one-extra-base contradiction, the stronger exact residue,
and the combined rank restriction. There is no verified
D18 central solution and no claim that the remaining
proportions or higher-deficiency cases are impossible.

## Independent arithmetic replays through \(10^9\)

There is also no eligible D18 core at most \(10^9\).
The [factor sieve](core-census-18.cpp) and the separate
[divisor sum sieve](core-census-18-divisors.cpp) both
cover all 3,174,603 odd multiples of 105 in this range
with \(v_3(A)=1\). The first factors \(A/105\).
The second never factors the candidate cores. It
sieves the ordinary divisor sums of odd quotients \(m\)
and recovers
\[
 \sigma(105m)=192\sigma(m)-160[5\mid m]\sigma(m/5)
 -168[7\mid m]\sigma(m/7)+140[35\mid m]\sigma(m/35).
\]
Terms with false indicators are absent. This is the
product over the two shared primes of the local identity
\(\sigma(p^{e+1})=(p+1)\sigma(p^e)-p\sigma(p^{e-1})\),
with the second term absent at exponent zero and \(3\nmid m\).
The outputs match exactly and give only \(A=105\), which
is not eligible since \(13\nmid A\) (and it is not G).
These are arithmetic core censuses, not finite trials
of the entire completion.

Thus any possible odd weird member of the above rough
D18 central family has \(A>10^9\), and \(N>10^{99}\).
Indeed the ten fresh bases are all at least \(A-2>10^9\),
where the last strict inequality follows because \(A\) is
an odd multiple of 105 and exceeds \(10^9\). This bound
does not concern odd weird numbers outside this region.

Team Nonexistence independently checked the all-deficient-
multiple restriction, core reduction and exact terminal
bracket, signs and rank argument. The director's two core
replays supply the separate finite cutoff.
