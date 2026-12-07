# E8 dominant square: maximal palette saturation and output multiplicity

7 December 2026. This is conditional on the director's independently reconstructed E8 dominant-even-block reduction in `e8-dominant-even-review-terra.md`, and on the cited Bang–Zsigmondy primitive-divisor theorem. The exact palette products are checked by the accompanying finite sieve and integer products; independent review is outstanding. No actual E8 example is claimed.

Suppose an odd N with actual σ(N)=2N+8 has a dominant even-height block. Then N=p²H, H=p²−3p+1, σ(H)=2(p−2)², p≡23 or 47 mod60, and H=q^b times even-height blocks with q≡b≡1 mod4. Every prime divisor of H is ±1 mod5, and 5∤H: the discriminant of the polynomial is 5 and reciprocity applies. The least p allowed is 23, and

    I(H)=2−2(p−3)/(p²−3p+1) ≥ 882/461 > 2−2/p.              (1)

The first four eligible odd primes are 11,19,29,31. Their saturated product is 187891/151200<882/461, so H has at least five distinct prime factors. All but one of its blocks have exponent at least two; taking its five smallest bases gives H>(11·19·29·31)². Since H<p²,

    p>187891.                                                    (2)

Sort all odd primes congruent to 1 or 4 mod5. The exact finite products satisfy

    ∏_{i≤1369} r_i/(r_i−1) < 2−2/187891,
    ∏_{i≤1370} r_i/(r_i−1) > 2,
    r_1369=24841,  r_1370=24851.                               (3)

For any set of at most 1369 distinct allowed bases, its saturated product is at most the first product. Equations (1)–(3) contradict that possibility. Therefore

    ω(H)≥1370,    ω(N)≥1371.                                    (4)

The bound is independent of heights, spread and the particular q. It is the maximal rank cutoff from saturating the bare ±1-mod5 palette at the limiting index 2: the 1370-prime product already exceeds 2. This does not assert existence of any qualifying H, and other exact output restrictions could potentially strengthen it.

## Actual output multiplicity

For each even block r^{2a}||H, choose any odd prime d|2a+1. Bang–Zsigmondy supplies a prime ℓ|σ(r^{2a}) with ord_ℓ(r)=d; its standard exceptions do not occur for odd r and odd d≥3. Since d|ℓ−1, the prime ℓ is not a Fermat prime. The factor σ(r^{2a}) is odd and divides

    σ(H)/2=(p−2)².

Assign one such ℓ to each of the at least 1369 even blocks. If several blocks use the same ℓ, each contributes at least one to the actual output valuation; hence their total count is bounded by 2v_ℓ(p−2). Summing gives

    Ω_nonFermat(p−2) ≥ ceil(1369/2)=685.                         (5)

This counts prime factors with multiplicity; it does NOT assert 685 distinct primes or distinct suppliers. If b>1, the Euler block also has an odd-order primitive non-Fermat output because (b+1)/2>1 is odd, but at the even rank threshold this does not improve the rounded bound 685.

Every non-Fermat prime is at least 7, while p≡2 mod3, so p−2 is additionally divisible by 3. In the p≡47 mod60 lane it is also divisible by 5. Therefore

    p−2≥3·7^685 >10^579,
    p−2≥15·7^685 >10^580   in the p≡47 mod60 lane.             (6)

The outputs 3 and 5 are Fermat primes and are not double-counted in Ω_nonFermat. Since H>p²/2 for p>7, (6) gives N>10^2315 generally and N>10^2319 in the p≡47 lane. These lower bounds are conditional on the dominant even-block E8 branch, not on all odd weird inputs.

## Scope and a local sharpness control

The [checker](check-e8-saturation-terra.py) constructs every eligible prime through 24851 by an elementary sieve and compares the actual integer products without floating point. It records hashes of the exact numerator and denominator. This is the limited palette calculation requested for the saturation bootstrap, not a search for N or a finite-rank classification.

The rank-1370 saturation crossing remains even under several true local restrictions. Let L be a common multiple of 4,9,25 and ℓ(ℓ−1) for every prime ℓ in the 1370-prime palette. In the p≡23 lane take Euler base q=41, exponent 1+nL, base 19 exponent 2+nL, and every other base exponent nL. In the p≡47 lane take q=29 at exponent 1+nL, base 19 at exponent 2+nL, base 41 at exponent 4+nL, and every other base exponent nL. Here n≥1.

The actual divisor sums tend to the 1370-prime saturation product. For an input prime ℓ, exponents congruent mod ℓ(ℓ−1) give the same geometric output modulo ℓ, covering also the r≡1 mod ℓ case; a block's own output is 1 mod its base. The only nontrivial seed outputs are

    σ(41)=42,  σ(29)=30,  σ(19²)=3·127,
    σ(41⁴)=5·579281,

all coprime to the palette product. Consequently both formal H_n satisfy gcd(H_n,σ(H_n))=1 and v₂σ(H_n)=1. The construction also has v₃σ(H_n)=2 in both lanes, and v₅σ(H_n)=0 or 2 in the p≡23 or 47 lane respectively. These valuations match the minimal same-E lane budgets. They do **not** prove that σ(H_n)/2 is a square, that H_n=p²−3p+1, or that any E8 input exists; in fact their indices eventually exceed two. They show only that the saturation boundary survives the stated local tests.
