# Divisor sums at all sufficiently large exponents of one prime

Fix a prime p and an integer h≥1 coprime to p. For each a, choose the full divisor set of hp^a, or its proper divisor set. Write T_a for the sum of the chosen divisors. There is a finite decision procedure for whether, for one fixed integer F and every sufficiently large a, **all integers from F through T_a−F** can be represented as sums of distinct chosen divisors. It applies separately to the full and proper sets, with no abundance or prime-order assumption.

## The criterion

Let W consist of all b p^j for b|h and j≥0. Its integer subset sums must have finite complement. Additionally, for each distinct c=d/p^k≥p, d|h and k≥0, require

    A(c) = Σ_{b|h} b p^(1−L_b)/(p−1) > c,
    L_b = min{j≥0 : b/p^j < c}.

Omit c=h for the proper-divisor test. The list is finite. If both conditions hold, F can be the conductor of W, the first integer above its last missing sum (zero if none). The precise holes eventually consist of the missing sums of W and their reflections about T_a/2.

**Proof.** Necessity of a finite complement follows by fixing an integer ≥F and letting T_a grow. For h>p the actual grid terms below p^(a+1) form a magnitude prefix of W, all proper. Team Nonexistence's prefix lemma shows that every sufficiently long prefix, of total V, covers [F,V−F]. Indeed, large successive grid terms have gaps tending to infinity, since for each k all sufficiently large terms are multiples of p^k. If the next term is w, all integers from F to just below the following term are representable after w is included. This interval overlaps the w-translate of the old covered interval once the next gap is ≥F. Iterating gives coverage up to V minus a fixed constant. Reflection closes the interval to V−F for large V. Details and explicit bounds for the least-prime case are in [the team's proof](least-prime-fringes.md).

The finitely many remaining terms are w=c p^a, in increasing c order. For all sufficiently large a the exact sum V of their smaller actual divisors is

    V = p^a A(c)−σ(h)/(p−1).

On ray b the eligible exponents are 0 through a−L_b, giving the formula by geometric summation. If A(c)>c then eventually V−w≥2F−1. The intervals [F,V−F] and its w-translate overlap or adjoin. If A(c)≤c, the integer w−1 lies strictly between V and w since σ(h)>p−1. It is unrepresentable; both its distances to the ends grow without bound. In the proper case w itself is included in T_a. When h<p there are no such upper terms. Both chosen divisor sets are initial magnitude prefixes through hp^a, with the last term removed for the proper set. The argument includes h=1. The case h=p is excluded by coprimality.

To decide completeness of W, read the base-p digits r of a proposed sum from least to most significant. Let D be all divisor sums of h. Start with the carry set {0}; replace R by all nonnegative integers (u+d−r)/p for u in R, d in D, when the quotient is integral. Every carry is at most σ(h)/(p−1). A finite canonical input is attainable exactly when its last state contains zero. The finite subset automaton has infinitely many missing positive inputs exactly when a reachable cycle can lead to a rejected word ending in a nonzero digit. Otherwise the portion leading to rejection is acyclic. A longest-value path computation gives the largest missing integer. The implementation is exact; the number of possible states can grow exponentially.

## Finite certificates and an application

A direct seed induction often finds the first working exponent. Write P_a for the proper (or full) sumset. Then P_(a+1)=pP_a+D. Suppose P_a contains [F,T_a−F]. Group the digits in D by their residue r modulo p. The translates by the digits in each residue cover a progression if the largest within-row consecutive gap is ≤p(T_a−2F+1). Suppose all residues occur and T_a−F≥pF+max_r min D_r−1. Then the old interval, which embeds in the next layer, covers the low end of every progression. Its reflection covers the high end, since D is symmetric about σ(h)/2. Both inequalities persist. Once all grid terms below F are present, the fringe is exact at every subsequent height.

At p=3, h=325, the finite certificate starts at exponent 5. For h=55 and 65 the full sets have an internal gap, while the proper sets stabilize with low holes {2,7,22} and {2,7,11} from exponents 2 and 3 respectively. These are deficient bases. Their gap yields witness equations for **unbounded tail rank and unrestricted exponents**. If B=55·3^a (a≥1) or 65·3^a (a≥2), U>1 is odd and coprime to B, and E=σ(BU)−2BU>0, any weird completion satisfies σ(B)−B<E<B or E>σ(B). If every prime of U exceeds E, the condition is also sufficient. In the first window we classified all allowable small primes even without that hypothesis. [Full criteria and proof](rough-55-65-windows.md)

For B=165 exactly two actual excess values can occupy the central window. In the table, U is odd and coprime to 165. The specified small primes are optional, at arbitrary positive exponents. Every other prime factor must exceed E.

| E | Exact equation | Allowed primes ≤E | U mod 48 | Minimum required distinct primes in U |
|---|---|---|---|---|
|138|48σ(U)=55U+23|61, 113, 131|31|23|
|150|48σ(U)=55U+25|67, 73, 107, 137|17|22|

Any solution satisfying an entire row gives an odd weird number 165U. The other central excesses, 126 and 162, contradict the equation modulo 3. Initial bounds of 22 in both rows follow by saturating the smallest eligible primes, whose product of q/(q−1) must exceed 55/48. If none of the exceptional primes occur the bounds become 28 and 30 respectively. All 24 choices of exceptional support are enumerated in the certificate. The original existence question remains open.

At E=138 and rank 22 the largest prime is <248, using the maximum contribution of the preceding 21 primes. Only two supports pass saturation, with largest primes 239 and 241. On both supports an exact terminal-prime-power division excludes the case where every exponent except one is at most three. In 48σ(U)=55U+23 each σ(q^e) must be coprime to 55·23·rad(U). For fixed m=U/q^e the final power obeys [48qσ(m)−55(q−1)m] q^e = 48σ(m)+23(q−1). The bounded calculation has a planted exponent-seven control. Two independent programs then excluded *all* exponent choices on both supports, proving the improved bound of 23 in the first row. One bisects each prime's allowed exponents, comparing exact minimum and limiting indices. Every terminal box is on one side of the equality, over 848,255 and 719,873 visited nodes. The second program independently bounds the sum of the logarithmic losses −log(1−q^(−e−1)). It encloses each loss by a rational positive series with a rigorous remainder. All exponents ≥10 are enclosed together and each possible support is tested against the whole interval 55/48 < I(U) ≤ (55+23/rad(U))/48. It found zero surviving boxes on either support and accepted planted products in both. The loss enclosures use integer outward rounding at precision 192 bits. This improves the first row without bounding the integer size or any prime exponent.

## Reproduction and attribution

Run these commands from this directory using Python 3.

    python fringe.py
    python seeds.py
    python targets.py
    python minrank.py
    python unbounded_rank.py 239
    python unbounded_rank.py 241
    python loss_audit.py
    python check_least_prime_fringes.py
    python check_rough_axis_windows.py

The director derived the exact shape inequalities, seed induction, coprime-tail reductions and rank calculations. Team Nonexistence proved the least-prime interval theorem, checked the exact shape criterion, independently obtained the carry automaton, and found the unrestricted small-prime and upper-interval extensions. Both construction and proof teams received the witness equations. The computations compare 339 small coprime choices and 2,906 individual normalized divisor sums against direct enumeration. The referee's independent review of this checkpoint is pending.
