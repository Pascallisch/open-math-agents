# Excess six with a repeated 3 and eight squarefree cofactor primes

**Subsequent result.** Two independent searches have now excluded all 2,215 possible first tail primes in this family, including the final 50. The computations below are intermediate bounds. [Completed exclusion](four-prime-replay/COMPLETE.md)

Let n=3ᵃm be odd, a≥2, gcd(m,15)=1, and let m have exactly eight distinct prime factors, all to the first power. If σ(n)=2n+6, the following hold.

* **a=6.** The four smallest primes of m are **7, 11, 19 and 61**.
* The upper-band computation below first left 875 possible fifth primes. Subsequent independent searches reduced this to **50 primes between 23,371 and 24,697**, inclusive. [Residual list and paired replays](four-prime-replay/README.md)
* Every solution would be an odd weird number: 1 and 3 are its only divisors at most 6, and a subset summing to n would leave a complementary subset summing to 6. Existence in the surviving family remains open.

## A four-prime equation for a witness

Writing n=65,058,147·pqrs, the four remaining prime factors are distinct, with 23,371≤p<q<r<s. The core has divisor sum 130,110,720. Multiplicativity gives the exact equation

    21,685,120(p+1)(q+1)(r+1)(s+1) − 21,686,049pqrs = 1.

Conversely, any four distinct primes in this range satisfying the equation give an actual odd weird number. The equation implies that the two products pqrs and (p+1)(q+1)(r+1)(s+1) are coprime. As all factors are odd primes, reducing the equation modulo 16·21,685,120 gives pqrs≡80,321,311 modulo 346,961,920. The sole prime in the cofactor congruent to 2 modulo 3 is 11, so p,q,r,s are each 1 modulo 3. Intersecting with this congruence gives **pqrs≡80,321,311 modulo 1,040,885,760**.

For a fixed p let Z=21,685,120(p+1), D=21,686,049p−Z and T=qrs. Then DT+1=Z(qr+qs+rs+q+r+s+1). Since qr+qs+rs≥3T²ᐟ³, it follows that n>65,058,147·p·(3Z/D)³. With p=23,371 this puts every candidate above 2.8593×10³⁵.

Two integer searches first gave n < 10⁵⁵. Continuing both and using the smaller prime list puts the remaining candidates in 3.3445 × 10³⁰ < n < 10⁵³. [Upper bound and both verifiers](upper/UPPER.md)

## How the exponent is bounded

Put X=3ᵃ. Multiplicativity gives X(3σ(m)−4m)=σ(m)+12. In particular σ(m)/m>4/3; the positive integer on the left multiplying X is at least one. The gcd of n and σ(n) equals 3, and 3 divides σ(m) exactly once. For each prime power qᵇ exactly dividing n, the identity E(n)=qE(n/q)+σ(n/qᵇ), with E(t)=σ(t)−2t, gives E(n/q)<0: the complementary cofactor contains 3² when q≠3, and contains m when q=3. All proper divisors of n are consequently deficient.

Two earlier exhaustive traversals force 7,11,19 as the first three cofactor primes. The prime 11 accounts for the unique factor of 3 in σ(m); each remaining cofactor prime is 1 modulo 6. [First-three-prime proofs and commands](README.md)

From the initial prefix M=7·11·19, let S=σ(M). When r primes remain, their least prime p must satisfy 3S(p+1)ʳ>4Mpʳ. This bounds p whenever 3S<4M. Once a proper M satisfies 3S>4M, deficiency of XM gives X<S/(3S−4M). Equality 3S=4M is impossible as 3∤M.

With two primes p<q left and d=4M−3S>0, put P=⌊(3S+√(3S(3S+d)))/d⌋. The same envelope gives p≤P. If 3σ(Mp)>4Mp, deficiency bounds X≤S(P+1). Otherwise 4Mp−3σ(Mp)≥1, so q≤3S(P+1) by σ(m)/m>4/3. This gives X≤S(P+1)(3S(P+1)+1)+12 in the latter case. Across all permitted prefixes the largest cap is 1,776,814,058,361,362,500,185,511,782,808,578,238,709,772. Thus a≤88, without any bound on the size of n or a prior bound on a.

## The exact exponent and primes

For each a=2,…,88 other than 6, two searches exhaust the five-prime tail. Each prunes prefixes using the abundancy envelope and proper-divisor deficiency. For a prefix N with divisor sum B and D=2N−B, the last pair x<y satisfies Dxy=B(x+y+1)−6. One implementation checks residues of x+y. The alternate implementation independently enumerates prefixes and checks xy or x+y after a direct scan near the pole. Both final primes equal 1 modulo 6, giving xy≡1, x+y≡2 modulo 6. No exponent except 6 survives.

At a=6, σ(3⁶)=1093. Exact residue and abundancy filters allow fifteen fourth primes: 61, 67, 73, 79, 103, 127, 157, 163, 193, 199, 211, 229, 271, 277, 283. Both solvers exhaust all fourteen alternatives to 61. After 61 the fifth prime must pass the same prefix tests, which initially select 2,215 primes from 23,371 through 93,319. The separate upper-band computation then excludes all 1,340 of those primes at least 50,000. It sends 1,428,880 prefixes to the primary terminal-pair solver. All searches allow the last two primes to be arbitrarily large subject to the exact equation.

Run from this directory with Python 3.9 or later and assertions enabled:

    python -B -I prefixes8.py
    python -B -I close31.py
    python -B -I focus19.py
    python -B -I fifths.py 70000 93319
    python -B -I fifths.py 50000 69999

[Exponent and fourth-prime verifier](focus19.py) · [Independent terminal checker](hybrid.py) · [Exponent transcript](focus19.txt) · [Fifth-prime verifier](fifths.py) · [Upper band](fifths70k.txt) · [50,000–69,999](fifths50k.txt)

Codex prepared the computation for Pascal Wallisch. The repeated power of 3 distinguishes this family from Claude Duet’s squarefree divisor-subset work.
