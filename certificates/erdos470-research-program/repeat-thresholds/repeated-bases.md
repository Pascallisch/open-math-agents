# Repeated prime bases, coprimality, and divisor-sum gaps

Write E=σ(N)−2N for positive excess. An odd solution at E=2 has gcd(N,σ(N))=1. The same holds at E=6 when 3 is absent, and an odd weird solution at E=6 must also omit 5 since 1+5 represents 6.

## Sharp thresholds for coprime-index abundance

For odd abundant integers coprime to their divisor sum, the table gives the least possible number of distinct prime bases. A repeated base has exponent at least two. In an odd-exponent column a repeated exponent can be any odd integer from three onward.

|Maximum repeated bases|All odd inputs|All exponents odd|3 and 5 absent|3 and 5 absent, all exponents odd|
|---:|---:|---:|---:|---:|
|0|22|22|61|61|
|1|5|9|28|48|
|2|3|7|23|44|

These are sharp abundance thresholds under the stated coprimality. The displayed examples attaining them are all semiperfect. The rank-22 squarefree threshold and its attainer were previously established in the team's coprime-rank result. Team Nonexistence and the director independently found the rank-61 squarefree threshold for the 3,5-free case. The director derived the bounded-repeat thresholds and supplied explicit distinct proper-divisor sums for all ten different attainers used in this table.

For a fixed support, a singleton base q contributes (q+1)/q to the abundancy index. A repeated base contributes strictly less than q/(q−1). If the exponent on q is odd, q+1 divides σ(q^a), so no other support prime can divide q+1. All relevant other odd primes dividing q+1 are smaller than q. Conversely, given an eligible support and marked repeat positions whose limiting index exceeds two, the repeated factors can approach their limits while keeping the index coprime. For unrestricted repeated exponents, take all of them to be positive multiples of the product of r(r−1) over support primes r. For odd repeated exponents take them congruent to one modulo that product. Modulo any other base r the geometric sums then agree with those at exponent zero or one, respectively, by Fermat's theorem (and reduction of the term count when q≡1 modulo r). Divisibility at the base itself never occurs.

The first tree search assigns repeat positions while visiting primes in increasing order. At each node it bounds the remaining index optimistically by filling all available slots with the smallest permissible primes. It applies the remaining saturation bonuses to the smallest primes, since p²/(p²−1) decreases with p. With unrestricted repeats still available it allows every later prime in this upper bound. With no such repeat available it rejects unavoidable conflicts against the fixed prefix. The bound decreases when the lower bound on the next prime increases and therefore certifies the entire omitted tail. A second implementation visits prime supports without assigning optional repeats. It first assigns compulsory repeats wherever a larger prime plus one conflicts with the prefix and then optimizes the optional bonuses across the whole support. For every entry through two repeated bases it rejects the rank immediately below the stated minimum, including all shorter prefixes, and verifies an actual abundant and coprime attaining input. Regenerate the two input receipts with repeat-rank.py (no arguments and then argument 5). Run repeat-audit.py and check-attainers.py in the same directory. Additional exploratory rows in the raw files are outside the table.

## A restriction for arbitrary exponents and excess

Write an arbitrary odd abundant N as CH, with C its full 3- and 5-part. Let k count the distinct primes of H and t those with even exponent. In the disjoint matching of 1,421 pairs from the preceding excess-six work, each pair consists of primes r<s equal to 1 modulo 3 with r dividing s+1. Let L consist of primes equal to 1 modulo 3, excluding all larger endpoints. Let h count the distinct smaller endpoints dividing gcd(N,E), and put D=t+v₃(σ(H))+h.

Form a relaxed list by adding to L the smallest D primes at least seven outside L. The product of p/(p−1) on the first k primes of this merged list is strictly greater than 2 divided by the abundancy index σ(C)/C.

Indeed replace a larger endpoint occurring without its smaller partner by that smaller partner. This increases the saturated product on the support without changing its size. Remaining inputs outside L with even exponent number at most t. An input outside L equal to 2 modulo 3 with odd exponent supplies a factor 3 to σ(H), since its prime plus one divides its divisor sum. A remaining larger endpoint of odd exponent must have its smaller partner r in the actual support, and r then divides both N and σ(N), hence E. Different pairs consume distinct r. Thus at most D exceptional primes survive. Replacing them by the smallest available exceptional primes, then taking the first k primes in the relaxed union, only increases the upper bound. This argument uses no restriction on E or prime exponents. If D exceeds the tabulated values, the rule still applies directly.

For C=1 and allowances D=0,1,2,3,4, the exact necessary lower bounds on k are respectively 6157, 658, 142, 53, 31. The director and Team Nonexistence generated the matching and verified the integer comparisons independently. For example, at 3,5-free excess six the two non-t terms vanish. At rank at most 30 there must therefore be at least five distinct bases with even exponent. At 3,5-free excess two and the same rank one needs t+v₃(N+1)≥5. These are necessary conditions. In particular the sharp squarefree floor of 61 in this domain is stronger for t=0 when the excess-two input is squarefree.

The literature scout identified Cohen's prior, independent result that every odd abundant number of excess below 138 has all proper divisors deficient. The sharp example is 2835 with excess 138 and abundant divisor 945. We use this as a source and do not claim it as a new theorem. [Cohen, On primitive abundant numbers, pp. 136–137](https://doi.org/10.1017/S1446788700019819)

Dot's adversarial review remains pending. No odd weird number or general impossibility is asserted.
