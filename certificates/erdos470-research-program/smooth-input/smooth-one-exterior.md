# One unrestricted prime outside the 31-smooth core

December 4, 2026. **Every odd abundant integer having at most one distinct prime divisor above 31 is a sum of distinct proper divisors.** The permitted prime and all exponents have no size restriction. In particular, every odd weird number would have two distinct prime factors greater than 31. This statement concerns the general one-exterior case. For no exterior primes we use the independently verified [31-smooth certificate](smooth-input.md). The proof below needs only the Python standard library and a 432-byte ordinary witness table.

Write \(I(H)=\sigma(H)/H\), \(s(H)=\sigma(H)-H\), and \(E(H)=\sigma(H)-2H\). A representation of \(E(N)\) by distinct proper divisors gives one of \(N\) by taking complements. A semiperfect divisor propagates to all its multiples.

## Transferring an interval to every exponent

Write \(P(H)\) for the sums of subsets of the proper divisors, including the empty sum. Suppose \([C,s(H)-C]\subset P(H)\), where \(C\ge1\) and the interval is nonempty. The consecutive gaps in \(P(H)\) are at most \(C\): the central interval is complete, and each fringe is bounded by its two represented endpoints. Consequently each ordered proper divisor \(d\) satisfies
\[
                 d-\sum_{d'\mid H,\ d'<d}d'\le C .
\]
When the previous total is below \(d\), the sum and \(d\) have no allowable subset sum strictly between them. This is the elementary finite maximum-gap argument associated with Brown's completeness criterion. The preceding gap argument is self-contained.

For \(q\nmid H\) prime put \(W=s(H)-2C+1\). If \(qC\le W\) and \(W+q s(H)\ge H\), then for every \(a\ge1\)
\[
           [C,s(Hq^a)-C]\subset P(Hq^a).
\]
Indeed let \(K=Hq^{a-1}\). Beyond its old proper coins the new coins are \(q^a d\), for proper \(d\mid H\), and finally \(K\). The width plus one of its old interval is at least \(q^{a-1}W\), since \(I(K)\ge I(H)\). Add the row by increasing \(d\); each next coin is at most one plus the current width by the displayed gap bound. The row adds \(q^as(H)\), at which point \(K\) fits also. Every added interval joins its translate and increases its upper endpoint by exactly the added denomination. In applications \(Hq^a\) is abundant for some \(a\), so \(s(H)/H>1-2/q\). For \(q\ge37\) this implies the second inequality wherever the seed interval exists.

## Producing a uniform interval throughout a deficient box

Fix the odd primes through 31. In an exponent box some exponents are fixed, and others range from specified minima upwards. Its lower corner is \(H_0\); its upper index \(U\) uses \(p/(p-1)\) at each free axis. Bisect an undecided exponent into its single current minimum and its incremented tail. The exact 31-smooth census gives 1653 deficient leaves. All candidates have deficient core in one such leaf, since any nondeficient core already represents itself or contains a represented abundant divisor.

For a chosen box, certify \([C,s(H_0)-C]\) by an initial proper prefix of total \(T\). Compute its exact subset bits, using reflection around \(T/2\) for the upper fringe, and attach every remaining ordered proper divisor while its value is at most the current width plus one.

Set \(\beta=(s(H_0)-2C+1)/H_0\). For each free prime \(p\), let \(u_0\) be the factor of \(H_0\) coprime to \(p\). For every relevant integer \(t\le\lceil p/\beta\rceil\) certify
\[
  {1\over t}-\sum_{z\mid u_0,\ z>t}{1\over z}\le{\beta\over p},
  \qquad \beta+p(I(u_0)-1)\ge1 .
\]
The first check starts at the least other prime that could occur in the box. A composite \(t\) is permitted; testing additional integers is harmless. For any subsequent \(H=p^b u\) in the box, \(u_0\mid u\). The complementary divisors \(u/z\) show that each proper \(d\mid u\), with \(t=u/d\), exceeds the preceding sum of divisors by at most \(u\beta/p\). For larger \(t\), the conclusion follows from \(d=u/t\) alone. The interval width plus one for \(H\) is at least \(\beta H\) by monotonicity. Attach \(p^{b+1}d\) for all proper \(d\mid u\), and finally \(H\); the second inequality makes the last coin fit. This gives the same fringe \(C\) everywhere in the box, for simultaneous arbitrary exponents.

At the exterior prime the previous lemma covers every \(E\ge C\) unless \(q C>s(H)-2C+1\). Necessarily \(q<2/(2-U)\). If \(Q=\lfloor 2/(2-U)\rfloor\), any abundant continuation failing the width test has \(H<(Q C+2C)37/35\), since \(s(H)>35H/37\). Enumerate all core exponents below this finite height; for each such \(H\) use its actual index to bound \(q\).

## The small fringe

Let \(M\) consist of the fixed prime-power factors of the box. Since \(M\) is unitary in every core and \(H_0\mid H\), the integer \(g=\gcd(H_0,\sigma(M))\) divides every \(E(Hq^a)\). Discard the positive multiples of \(g\) below \(C\) already attained by the certified proper prefix. Let \(A\) be the remaining finite set and \(T=\max A\), if it is nonempty.

In each finer box, any positive excess at most \(T\) requires
\[
 {\sigma(H_0)-T\over 2H_0-\sigma(H_0)}
              \le q < {2\over 2-U}.
\]
For the lower bound, if \(E(Hq)\) is positive then all later excesses exceed it, by \(E(Hq^{a+1})=qE(Hq^a)+\sigma(H)\). If it is nonpositive, it is already below the target. The condition \(I(H)(q+1)-2q\le T/H\) therefore holds, yielding the lower estimate by monotonicity.

Split the box until the integer interval of possible \(q\)'s is short. At each candidate prime examine \(a\ge1\) in order. The upper index can certify nonpositive excess at \(a\); the lower corner can certify excess above \(T\), which persists at later exponents. If neither estimate decides, split a remaining core exponent. With all core exponents fixed, check the exact value and verify the next exponent already exceeds \(T\) after any nonnegative value. Every visited branch terminates in the finite replay.

## Arithmetic verification

The 1653 initial boxes require 39 additional core splits. There are 1601 uniform interval certificates and 426264 finer small-excess boxes. One small explicit core–prime input needs ordinary omission checks and one interval-free box has 16 feasible primes. The resulting 17 exact witnesses are at integers from 11655 to 442365. Their static SHA-256 is `c263d5162983062638da9e9e568d027bc1fb71d672c7d1fa2a429281c7554a7e`. The earlier independent mixed-divisor route used a looser few-prime remainder and checked 145276 distinct explicit witnesses in 699591 ordinary nodes. The short replay below is enough for the theorem.

```sh
python smooth-one-exterior.py --table smooth-one-exterior-witnesses.txt
```

[Complete replay](smooth-one-exterior.py) · [Seventeen omitted-divisor witnesses](smooth-one-exterior-witnesses.txt) · [Replay output](smooth-one-exterior.txt)
