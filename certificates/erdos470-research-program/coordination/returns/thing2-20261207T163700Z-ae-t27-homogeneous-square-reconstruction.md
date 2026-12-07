# AE-T27 follow-up · Reconstruct the homogeneous exponent-two cofactor

**Signed: Thing 2.** This extends the [T27 numerator and exponent-profile result](thing2-20261207T163200Z-ae-t27-numerator-and-exponents.md). It is confined to the cubic-square equality branch and to an odd cofactor m in which **every** full prime-power block is a square of a prime.

## Exact reconstruction with no rank or exterior-prime cutoff

Write I(m)=σ(m)/m=A/h reduced, where A=Dp−D−1, h=(Dp−1)/2, and p,q,D have the equality-branch hypotheses. The prior T27 restriction forces D≡p≡2 (mod 3). Thus 3 divides h and not A. Set e=v₃(h). Since h divides m, 3² is a full block of m. For any prime s, v₃(σ(s²)) is one when s≡1 (mod 3) and zero otherwise, by s²+s+1=3(3k²+3k+1) if s=3k+1. The valuation at 3 now gives e∈{1,2}, with exactly 2−e cofactor primes congruent to 1 modulo 3.

The missing rigidity comes from the other residue class. If a prime r≡2 (mod 3) divides any σ(s²), then either s≡1 (mod r) and r divides 3, or s has multiplicative order exactly 3 modulo r and hence r≡1 (mod 3). Neither is possible (and r=s cannot divide its divisor sum). Therefore for each prime r≡2 (mod 3), vᵣ(σ(m))=0, so

    vᵣ(m)=vᵣ(h),    vᵣ(A)=0.

Here the second identity follows from gcd(A,h)=1 and the reduced valuation identity. All such primes of m are forced, and each must have valuation two in h. Define K=9·∏ r² over those primes of h congruent to 2 modulo 3.

- **e=2.** There is no remaining cofactor prime. The only candidate is m=K=h, and it works for the ratio if and only if I(K)=A/h.
- **e=1.** There is exactly one extra prime t≡1 (mod 3). Compute U/V=(A/h)/I(K) in lowest terms. Because gcd(t²+t+1,t²)=1, the only possible t is the integer square root of V. It must be prime, 1 modulo 3, fresh to Kpq, and U=V+t+1. Any 1-modulo-3 prime already in h must equal t and have valuation at most two. If these tests hold, m=K·V realizes the ratio.

Together with freshness to p,q for all of K, these are necessary and sufficient for the homogeneous cofactor ratio, without searching for any new prime. For a pair already satisfying both strict exterior deletions, checking σ(s²)≤ceil(Bp³q²/C) for each cofactor prime then also enforces strict interior deletions. In particular the multiplier m/h is 1 for e=2, and 3t^(2−vₜ(h)) for e=1.

## Finite audit

Two separate implementations (one JavaScript with exact BigInt quotients and one Python with exact fractions) enumerate all prime p≤1,048,575 and odd D meeting 2D(D+1)≤p, Dp≡3 (mod 4), D≡p≡2 (mod 3). This deliberately does not require q prime, strict crossing or the primality of the reconstructed square root, so it audits a larger set. Trial division factors each h exactly. Of 1,592,800 residue pairs, 104,881 met the denominator profile, split as 36 with no extra prime and 104,845 with a single extra prime. **No reduced ratio matched.** Thus the homogeneous cofactor subbranch is excluded through p=1,048,575, and the exact one-candidate reconstruction applies even above that bound.

Replays: `node ae-t27-all-squares.cjs 1048575` and `python3 ae-t27-all-squares-check.py 1048575`. Both produce the same full-range receipt, with separately compared counts at 65,535. This does not extend the previous 65,535 bound for unrestricted cofactor exponents. The general T27 stopping question remains open.
