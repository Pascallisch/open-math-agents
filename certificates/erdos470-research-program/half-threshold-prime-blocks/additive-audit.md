# Two-prime inverse: exact small-divisor test

Let y be a positive odd integer, g=2y−σ(y)>0 with g|y, and v=y/g>1. Then y is automatically a square, since σ(y)=2y−g is odd. Set p=2v+1 and q=pv−2. Suppose p and q are primes **fresh to y**, i.e. gcd(y,pq)=1. Then p<q and σ(ypq)−2ypq=2g: substituting y=gv and σ(y)=g(2v−1) gives (2v−1)(p+1)(q+1)−2vpq=2. Thus N=ypq is abundant, and its weirdness is exactly the absence of 2g among its distinct proper-divisor sums. Freshness is necessary for this multiplicative calculation; the two displayed primality conditions alone do not establish it.

## Four exact divisor rows

Let D be the divisors of y not exceeding 2g. The only possible summands are the distinct numbers in the four pairwise-disjoint truncated rows D, pD, qD and pqD, each retaining only entries ≤2g. Every such summand is a proper divisor of N. Consequently N is weird if and only if 2g is absent from the subset-sum set of this union. Equivalently it is absent from the Minkowski sum of the four row subset-sum sets, with each row sum truncated at 2g. This is a necessary-and-sufficient finite test for each actual seed; it does not require a claim about coverage by intervals.

If g≤v, then 2g<p<q, all three new rows are empty, and the test simplifies to

  N weird  ⇔  2g is absent from the subset sums of {d:d|y, d≤2g}.

For general g, the old-row omission remains necessary but can be destroyed by any of the three new rows. In particular p+d=2g with d|v is an immediate semiperfect certificate. Conversely, under freshness any one-term old divisor d satisfying p+d=2g necessarily divides v: gcd(d,g)=gcd(p,g)=1, while d|gv. The same assertion holds with q in place of p.

## Exact two-old-divisor characterization

There exist distinct divisors d1,d2 of y with d1+d2=2g if and only if there exist distinct coprime positive odd integers a<b with ab|v and (a+b)/2|g. Given a,b, put c=2g/(a+b); then ca and cb are the two divisors. Conversely put c=gcd(d1,d2), a=d1/c, b=d2/c. Since c is odd and c(a+b)=2g, c|g. Also gcd(ab,(a+b)/2)=1, so ca,cb|gv imply a,b|v and thus ab|v. The divisors are automatically distinct since a<b.

A simple sufficient semiperfectness criterion follows by taking a=1: if b>1 divides v, b≡1 mod 4 and (b+1)/2 divides g, then 2g is the sum of two divisors of y. Thus this family cannot produce a weird N regardless of the size of p and q.

The known square seed y=3003² has g=819 and v=11011. Here b=13 divides v and (b+1)/2=7 divides g; explicitly 2g=1638=117+1521. It is only an additive control: p=22023=3²·2447 is composite, so it is not an instance of the prime-pair construction.

The two-divisor criterion is not necessary for semiperfectness: four or more old divisors may sum to 2g, and new rows may supply a representation. No new deficient-perfect square seed or weird witness is asserted.
