# Fixed-rank near-index bound with an even target denominator

Let n be odd with r≥1 distinct prime bases, gcd(n,u)=1, u/v>0 reduced with even v, and d=vσ(n)−un≠0. Put A=(3/2)^r and

    B=1+vA(r+Σ_{p|n}p/(p−1)).

Then

    n ≤ |d| B^(2^(2r)).

This is an effective rank-dependent bound linear in |d|. It is not uniform in r. Replacing B by 1+(5/2)vr(3/2)^r gives an explicit constant depending only on r and v.

Proof. For each prime power p^e||n, insert two index events at heights p and p^{e+1}: multiplication by p/(p−1), then by 1−p^{−e−1}. Sort the 2r events and insert an artificial STOP at Y=n/|d|, processing any ties in a fixed order. At an intermediate event state let F be the product of all processed prime-event heights, initially 1. Its rational index denominator is at most F, though not necessarily a divisor of F.

The current index never equals u/v. If any primes are active (saturated but not corrected), let P be the largest active prime. P survives in the reduced numerator: active denominators q−1 are less than P and completed denominators are powers of other distinct bases. Since gcd(n,u)=1, P∤u. If there is no active prime, the current denominator is odd, unlike reduced u/v. Thus the gap from u/v is at least 1/(vF).

The partial index is at most A. If X is the next event height or STOP, the total possible remaining absolute drift, including |d|/(vn)=1/(vY), is at most

    [A(r+Σ_{p|n}p/(p−1))+1/v]/X.

Compare this with 1/(vF): X≤BF. For a prime-event update F_new=FX≤BF². After k≤2r updates F≤B^(2^k−1), so at STOP, Y≤BF≤B^(2^(2r)). If Y<1 the final bound is immediate; otherwise all event heights used in this recursion are at least 1. The proof remains valid with equal heights and with either sign of d.

For N=3H with 3||N, E(N)=2 gives 2σ(H)−3H=1 and E(N)=14 gives 2σ(H)−3H=7. Here gcd(H,3)=1, so both are instances with u/v=3/2 and d=1 or7. The conclusion bounds H for each fixed number of its prime bases, but does not give a bound uniform over rank.
