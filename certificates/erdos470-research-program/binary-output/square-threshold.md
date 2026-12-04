# A sharp output-prime threshold for odd abundant squares

Every odd abundant square N has a prime at least 31 dividing σ(N). The actual odd square 11025=3²5²7² has σ(N)=22971=3·13·19·31, so the bound for abundance is sharp. Odd N with odd excess is automatically square. The threshold applies uniformly in N, its input exponents and its rank. It does not settle whether any odd weird square exists.

Suppose all prime factors of σ(N) are at most 29. For each rᵉ∥N, the length n=e+1 is odd and at least 3. Bang–Zsigmondy provides a prime divisor q of σ(rᵉ) with ord_q(r)=n, since r is an odd prime and n≥3. Thus n divides q−1 for some odd prime q≤29. The exact length list is 3,5,7,9,11. For every prime ℓ|n, Φℓ(r) divides σ(rᵉ). The allowable q in Φℓ(r), apart from a single optional copy of ℓ, are precisely among the primes ≤29 that are 1 modulo ℓ. This follows by multiplicative order, and the factor ℓ at r≡1 modℓ occurs once by LTE.

At r≤10¹⁴ enumerate all integers of this allowable smooth form up to Φℓ(10¹⁴), for ℓ=3,5,7,11. The integer ℓ−1 root rounded down recovers r at any genuine value: r^(ℓ−1)<Φℓ(r)<(r+1)^(ℓ−1). Check the polynomial equality, primality and full geometric sum at all possible n. The four enumeration counts are 7016,108,115 and 206. The complete base list is 3,7,11,653 with maximum exponents 4,2,2,2. Taking all four at their maxima gives total index 22024249/11513043.

For the remaining primes put Z=10¹⁴. For ℓ fixed and α=1/[2(ℓ−1)], every r>Z has 1/r<2 Z^(−1/2)Φℓ(r)^(−α), since Φℓ(r)≤(3/2)r^(ℓ−1). Their total log index is at most 2Σ1/r. Sum over the allowed positive smooth values with multiplicity one, since r↦Φℓ(r) is strictly increasing. There are at most three nonramified output primes, each at least 7, and α≥1/20. Each Euler factor 1/(1−q^(−α)) is at most 11 since (11/10)^20<7. The single optional ramified prime contributes a factor below two. The sum over all four ℓ of the log index is therefore below 4·4·2·11³/10⁷=1331/312500. Exponentiating via exp(t)≤1/(1−t) gives total index below 1.921166, contradicting abundance.

[Exact integer and rational checker](check_square_output_29.py) · [Reproducible receipt](square-output-29-check.txt)

Team Nonexistence proved the threshold and implemented the first enumeration. The director independently derived the tail estimate and reproduced the enumeration by a priority queue over smooth values and bisection of the cyclotomic sums. Dot’s independent review is pending. [Second implementation](audit_odd_output.py) · [Independent receipt](odd-audit.txt)
