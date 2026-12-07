# R372 — nonadjacent shifts and two exact targets at the adjacent minima

## A separated divisor need not be the next prime

In [R370](../threehundredseventieth/separated-first-pair.md),
retain the least prime \(p\), but replace the second prime
\(q\) in the two gap tests by **any** other prime \(w\mid Q\).
With the same cap \(p\le(3A-2D-8)/(2\beta)\) and support
\(P^+(Q)<\beta p^2\), the tests are
\[
             D+4<w-p\le T-5,\qquad w\ge3p-M+2 .
\]
Then the conclusion is the same: an abundant completion is
weird exactly at actual central excess \(T<E<A\), and for
\(D\mid2A\) it is always semiperfect.

Indeed all seed and low-excess constructions in R370 use
only those two rows. Once the seed of weights \(1,p,w\) is
installed, process every other weight in increasing order.
There may be unused prime weights below \(w\), or even other
weights, but the reserved-coin bridge applies to every
unprocessed weight at most \(P^+(Q)\). At a larger
composite weight, all smaller weights have been installed,
some as part of the seed, so the same predecessor count
applies. Installing \(w\) early can only increase available
width. The whole-size coin \(Ap\) remains disjoint from the
seed because the \(p\)-row was proper. The above-core
representations in R370 use only \(p,w,3p\) and full core
sums, and therefore require no ordering between \(w\) and
the other exterior primes.

Thus outside the actual central gap, any hypothetical
weird number with the indicated least-prime and support
bounds has a forbidden prime window. In the D6 case
\(p=A-2\) or \(A+2\), the second lower bound on \(w\) is
automatic from \(w-p>10\) (the difference is even). In
that case the forbidden window is
\[
                         p+10<w\le p+A-11 .
\]
This holds even if the second prime belongs to the
unseparated cluster.

## A separate exact short-excess classification at D6

Let \(A\) be a large odd deficiency-six two-hole G core,
with rough exterior cofactor \(Q\) and least prime
\(p\in\{A-2,A+2\}\). There is no upper prime-support
assumption **in this short-excess claim**. If \(AQ\) is
abundant and \(E<4p\), its only possible weird excesses are
\[
            E=2A,\qquad\text{or}\qquad
            p=A+2,\ E=3A-3 .
\]
In the second case, at the actual exact excess \(E=3A-3\)
it is weird **if and only if** every other exterior prime at
most \(E\) is among the prime members of
\[
                     \{2A-1,\ 2A+1,\ 2A+5\}.
\]
There is no bound on their exponents or on the number of
outside primes larger than \(E\). This is a witness
criterion if the exact arithmetic equation is achieved.

**Proof.** Any weird completion has \(E\ge2A\) by the
[earlier central-gap argument](../nonexistence/deficient-six-kernels.md).
The core satisfies \(16\mid \sigma(A)=2(A-3)\) by the
[large G core valuation](../nonexistence/reduced-central-gap.md).
Thus \(A\equiv3\bmod24\). As before \(E\equiv2A\bmod12\).
For \(E\le p+M\) with \(M=2A-6\), the R366 exact low
menu requires \(p=E-A+c\), \(c\in\{-2,2,4,8\}\).
Since \(12\mid E-2A\ge0\) and \(p=A\pm2\), this forces \(E=2A\).

For \(p+M<E<4p\) and \(E\ge3p\), use the divisor \(3p\).
The residual is odd and below \(p\), so it can fail only
at one of the odd central holes. If \(p=A-2\), these
possibilities are \(A-8,A-4\), leading respectively to
\(E=4A-14,4A-10\). If \(p=A+2\), the possibilities are
\(A-8,A-4,A-2\), giving \(4A-2,4A+2,4A+4\).
None is divisible by 6. In the remaining range
\(p+M<E<3p\) at \(p=A-2\), there is no multiple of six.
At \(p=A+2\), the multiples of six are \(3A-3,3A+3\);
only the first meets \(E\equiv2A\bmod12\).

Now take \(p=A+2\), \(E=3A-3\). Apart from core
divisors, only bare exterior primes can be used because
\(3p>E\) and \(p^2>E\). The core alone misses this target,
and \(E-p=M+1\) is too large. Each other bare prime
\(w\le E\) has an odd residual in \([0,M]\) and can fail
only if it is \(E\) minus an odd central hole. The four
possibilities are \(2A+5,2A+1,2A-1,2A-5\).
The last is forbidden by \(p+(2A-5)=E\).
Any two distinct allowed bare primes, including any pair
with \(p\), now sum to more than \(E\).
These statements prove both directions.

## From short excess to a full adjacent two-prime reduction

If in addition the second prime \(q\le p+10\) and
\(P^+(Q)<\beta p^2\) for \(1\le\beta\le4/3\), every
weird completion in this adjacent-minimum class has
actual \(E=2A\). The D6 variant of R369 supplies its
full interval above \(7p\), and R366 supplies the even
interval from \(4p\) through that threshold. The R369 cap
is automatic from \(A\ge315,\ p\le A+2\), and its gap
test is automatic from \(q-p\le10\). This reduces the
entire problem to the short-excess result. If \(p=A+2\),
then \(q\le A+12\) is below \(2A-1\), so it cannot be in
the odd-hole prime menu for \(3A-3\).

For 315 the only close pair of prime entries above the
adjacent minimum is \(313,317\), since 319 and 323 are
composite. This pair is incompatible at \(E=2A\) by the
old exact first-excess classification. Thus for core 315
and the close-pair/support hypotheses here every abundant
completion is semiperfect, at arbitrary rank and heights.
For 1155, close-pair support \(1153,1163\) is not excluded
by the old \(E=2A\) menu.

## Exact arithmetic for the new second target

Put \(a=A/3\). The target \(E=3A-3\) is equivalent to
\[
 2(a-1)\sigma(Q)=2aQ+3a-1,\qquad
 Q+1=\frac{a-1}{2}\,[2(\sigma(Q)-Q)-3].
\]
In particular \(2\sigma(Q)\equiv1\pmod a\), so
\(\gcd(a,\sigma(Q))=1\), in contrast to \(a\mid\sigma(Q)\)
at the old first target \(E=2A\).
Since \(8\mid a-1\), the odd bracket gives \(Q\equiv3\bmod4\).
Such an odd \(Q\) has \(4\mid\sigma(Q)\), and the bracket
is therefore \(7\bmod8\), and \(Q\) is not a square. Also \(v_2(Q+1)=v_2(a-1)-1\).
At the first target the exact equation instead gives
\(v_2(Q+1)=v_2(a-1)+v_2(\sigma(Q))\), hence
\(Q\equiv-1\bmod32\): first infer \(Q\equiv-1\bmod8\),
then \(4\mid\sigma(Q)\).

There are also exact block tests at the second target.
Every prime \(\ell\mid Q\) congruent to 2 mod 3 has even
exponent because \(3\nmid\sigma(Q)\). In particular
\(p=A+2\) has even exponent. As \(p\equiv2\bmod7\)
has order three and \(7\nmid\sigma(Q)\), this exponent
also avoids 2 mod 3. Hence the candidate necessarily has
\(p^4\mid Q\). The listed prime \(2A+5\) is actually
always composite, because \(5\mid A\). If \(2A-1\) is
prime and occurs, its exponent is even. At \(2A+1\) prime
the exponent plus one is coprime to 105, since the base
is 1 modulo each of 3, 5 and 7.

For the actual G core \(A=315\), the second target is a
particularly explicit new candidate system:
\[
   317\mid Q,\quad (Q,315)=1,\quad
   104\sigma(Q)=105Q+157,\quad
   s\mid Q,\ s\text{ prime},\ s\ne317,631\ \Longrightarrow\ s>942.
\]
Indeed 629 and 635 are composite, 631 is prime, and the
short-excess classification applies since \(942<4\cdot317\).
Any actual solution to this system has odd \(315Q\) weird.
No solution to it is asserted.

The director derived the nonadjacent-shift extension, short
classification, complementary close-pair closure and exact
second-target system. The earlier R370, R369 and R366
additive results and first-excess criterion retain their
attribution.

For the \(A=315\) system specifically, abundance requires
\(\sum_{s\mid Q,\ s\ {\rm prime}}1/s>3/315\).
If 631 occurs and there are at most six outside bases,
this sum is at most \(1/317+1/631+4/943<3/315\).
If 631 does not occur, even seven outside bases give at
most \(1/317+6/943<3/315\). Thus this construction needs
at least seven outside bases, or eight without 631.

Team Nonexistence independently audited the non-second-prime
transfer, the complete short-excess classification, close-pair
closure, exact \(A=315\) criterion and the terminal arithmetic
leading to the two target equations. The director's
[literal controls](adjacent-controls.py) check 542 short
targets and five explicit residue-menu cases. They test
representability of the proposed target, not actual excess
equality.
