# E942: a physical fourth-power/square prefix and a moving-square interval

Internal research note; no E942 solution or external approval is claimed. The trap seed H and its factorization are from the team's prior physical-seed work; the two fresh primes and their Pocklington certificates are from the earlier all-height fixed-pair control. The mixed use and the following elementary interval are the present calculation. This shape does not use the two-singleton terminal closure.

Put A=104 σ(H) σ(p⁴), B=105 H p⁴, d=B−A>0. For fresh q,s, direct use of the target equation for Q=H p⁴ q² s gives

    (d q² − A(q+1)) s = A(q²+q+1) − 157.              (1)

The left coefficient x is positive whenever H p⁴ q² s is an exact physical solution: deleting the prime block s lowers the divisor-sum index, and the solution has positive excess. For A>157, (1) also gives

    (d s−A) q² = A(s+1)(q+1) − 157 > 0,              (2)

hence s≥s₀=floor(A/d)+1. Inserting s₀ into (1), using x>0, yields the necessary quadratic inequality

    (d s₀−A)q² − A(s₀+1)(q+1) + 157 ≤ 0.              (3)

Together with x>0, this gives an explicit finite integer interval for q at each fixed p, without factoring a resultant or searching individual primes. It remains a very large interval and gives neither an admissible terminal nor a constructive guarantee. In addition, if gcd(A,q)=1 then (2) gives the necessary q-adic constraint

    A(s+1) ≡ 157(1−q) (mod q²).                        (4)

One must still require q and s to be distinct fresh primes, the real sigma factors and both gcd filters, and exact equality. The modular condition is necessary, not sufficient.

For the existing certified trap H, take p=359683477262617 and q=1000000000000000079. Pocklington certificates in the replay prove both primes, and the seed is assembled from its known marked factorization. Both project gcd tests pass for the actual T=H p⁴ q² and its actual σ(T); T is deficient with

    105T−104σ(T) = 64630243003941440383258528262901220301726136472447466174967841291921757093206634502934265279819938460081984905303169346479452725241.

The unique putative singleton (104σ(T)−157)/(105T−104σ(T)) has quotient 9090909091053013 and nonzero remainder 41208669579254147903098670981223815594882026316523309092554718617778217874393374820113960064518457688880872470357044861217859604534. Thus this physical prefix is not itself a witness.

For that same fixed p, (2)–(3) and x>0 give the exact integer bounds

    s ≥ 9009009009150351,
    9009009009150352 ≤ q ≤ 103220901148971908817548122902600.

These bounds apply to every positive integer terminal satisfying (1), before primality and freshness filtering. They do not cover varying p. Exact endpoint signs are verified by the script; no interval enumeration was performed.

The useful mod-3 shape restriction is inherited from the established parity filter: σ(H)≡2 mod 3 and a fresh singleton must contribute 2 mod 3. Therefore repeated blocks must have total output 2 mod 3, forcing an odd number of them with base 1 mod 3 and exponent 1 mod 3. In particular, a fourth power followed by a square and a singleton is the first two-repeat shape of this type; this example has p≡1 and q≡2 mod 3. This observation alone does not meet the equation.
