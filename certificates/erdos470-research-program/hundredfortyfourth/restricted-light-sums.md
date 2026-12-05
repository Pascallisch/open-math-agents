# Restricted sums of light fresh primes

Let N=C·B be a coprime product with C>1, and let Y be the subset sums of all divisors of C. Assume [F,U]⊂Y, 1≤F≤U. For a positive integer target n absent from the proper-divisor sums of N, put H=[0,F−1]\Y. Let q0 be the least prime dividing B. Fix k≥1 with kq0≥n−U, and let q1<⋯<qm be all the distinct primes dividing B with qi≤n/k.

If m≥k then

    k(m−k)+1 ≤ |{h∈H : h≡n−k (mod 2), h≥n−Σ_{i=m−k+1}^m qi}|.

Indeed each k-fold sum t of distinct qi is at most n and at least kq0≥n−U, so n−t belongs to [0,U]. If it were in Y, its old divisor subset together with those k bare prime coins would represent n. All these coins are proper divisors and are disjoint from old divisors since C>1 and gcd(C,B)=1. Thus n−t is a low hole; it has parity n−k. The sum is at most that of the largest k qi. Finally the restricted k-sum set of m increasing integers has at least k(m−k)+1 elements: from the first k-subset to the last, repeatedly increase a permissible index by one, producing k(m−k) strict increases.

Consequently m≤k+floor((|H|−1)/k) when m≥k; if H is empty the conclusion is simply m<k. Distinct odd primes also give Σ largest k qi≤k qm−k(k−1)≤n−k(k−1). Hence F≤k(k−1) already forces m<k; more generally one can count only holes h≥k(k−1) of the appropriate parity. The boundary kq0=n−U is included. This is a necessary condition at arbitrary rank and tail exponents; primes >n/k are not counted.

Equality control: C=3, Y={0,1,3,4}, F=3,U=4, tail primes 5,7, n=14, k=2. The number 14 is omitted by proper divisor sums of N=105; the only pair remainder is h=2, the sole even low hole. The refined inequality attains equality with m=k=2. This is an additive control, not a positive-excess example. The hypothesis C>1 avoids the degenerate C=1,N=q case in which a bare q is the entire number and cannot be used as a proper divisor.

This extends the pair analysis in late-pair-interval-audit.md to arbitrary k and removes its upper-target assumption; the old paper's pair interval location may still provide information about heavy primes outside the light set.
