# A movable-k square control and exact residual factorization

Let A=8633, B=8064, r be an odd prime, a odd, and R_a=1+r+...+r^a. The precursor equation AV−B sigma(V)=1, with V=r^a Z² and gcd(r,Z)=1, implies the square identity

    A Z² = r+k R_a                                    (1)

and the required value sigma(Z²)=(r−1+k r^a)/B. Conversely, after choosing an integer square solution of (1) and an integer

    S_req = (r−1+k r^a)/B,

the original residual factors exactly as

    A r^a Z²−B R_a sigma(Z²)−1
      = B R_a [S_req−sigma(Z²)].                       (2)

This gives a concrete movable-k search: for fixed r,a, solve AZ²=r (mod R_a). Each solution class Z=z0+tR_a has

    k(t)=(Az0²−r)/R_a + 2Az0 t + A R_a t².

Filter the quadratic k(t) for integrality and congruence requirements before factoring Z and computing the *actual* divisor sum. Equation (2) then provides an exact residual, not an approximation. If the actual sigma matches S_req modulo m but is unequal, the absolute residual is at least m B R_a. This is a quantization observation, not an obstruction to equality by itself.

## Actual fully factored square control

For r=9473, a=5,

    R_5 = 76292796547752930054,
    z0  = 1033946410274544101,
    t   = 2020,
    Z   = 154112482972871193253181
        = 41 · 383 · 9814206391955116427,
    k   = 2687533223080566010075325906560.

Direct integer arithmetic checks (1), k=16000 mod 16128, V=r^5 Z²=5513 mod 8064, gcd(V,sigma(V))=1, gcd(Z,906465r)=1, and 14632 r^5 < A Z², so this is in the square-dominant lane. The actual divisor sum of Z² and the required value are

    sigma(Z²) = 24407798120235118441187213983234592872402929703,
    S_req     = 25423831943220600349696551889620060940343023993.

They agree modulo 30 but differ by −1016033822985481908509337906385468067940094290, which is 2 mod 7. The exact precursor residual is 625089521892866573344906704306723660516723737791369872899800559946240; it is nonzero. The three prime factors of Z are fully certified, but the complete factorization of sigma(Z²) is not claimed. In fact the mandatory output Φ3(383)=147073 is prime and (8633·9473/147073)=−1, so the control fails the exact factorwise output screen as well. It is complementary to the earlier two-square control, which passed all output characters but did not match (1); neither is a witness.

Replay `python3 m6-square-k-control.py`. The integer-only verifier reads `m6-square-k-lucas.json`, containing 23 recursive full n−1 Lucas nodes proving primality of the input bases and the inert output. It checks all displayed exact identities, congruences, square dominance, coprimality, and the failed character without external packages.
