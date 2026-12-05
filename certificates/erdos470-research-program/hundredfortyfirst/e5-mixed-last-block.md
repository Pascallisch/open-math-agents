# Mixed-successor terminal inverse at Z=21609

Let Z=21609=3²7⁴, sigma(Z)=36413=13·2801, and let T be any deficient odd square divisible by Z, with all new input bases above 7. Put S=sigma(T) and d=2T−S>0. If a fresh prime q>7 and a>=1 satisfy

    sigma(T q^(2a))−2T q^(2a)=5,                         (1)

then the first q predecessor is deficient. Indeed if its excess were nonnegative, the next excess would be at least S>5, and subsequent excesses grow. Thus q>S/d. Multiplying (1) by q−1 gives a positive right side and forces q<2T/d=S/d+1. Consequently the *only* possible q is floor(S/d)+1, with equality at either endpoint excluded.

The exact equation further implies q|S−5 and q²|S−5+5q, by reducing modulo q and q². These are necessary tests, not sufficient: actual sigma equality remains required. Once q is fixed, exact excesses follow E_0=−d and E_{j+1}=qE_j+S. If E_2>5 then no positive even exponent can give 5.

## A reproducible bounded mixed-order family

The replay defines twelve fresh prime-power blocks:

    (23,4), (43,4), (67,4), (79,4), (83,2), (89,2),
    (101,2), (103,4), (107,4), (127,4), (131,2), (139,4).

Every one of the 4096 subset cores is deficient because the full core is deficient and index increases on adding blocks. The full core has gcd(T,sigma(T))=1, and every output prime of sigma(T) has (−10/ℓ)=1, with 5 absent; these properties pass to every subset. Thus this uses actual mixed successor factors 3 and 5, and the outputs survive the elementary factorwise exact-E5 character screen.

Of 4096 cores, 923 have a candidate q that is prime, >7 and fresh; 35 also pass q|S−5; two pass the q² test. Bit masks use the listed order with the first block as bit 0. Their first positive excesses already occur at exponent 2:

* mask 1146: q=11, excess 3502639047555042567025546710884531;
* mask 2191: q=17, excess 719920735834857408870131369299789045008425132749.

Both exceed 5, so (1) has no solution at any exponent for any of these 4096 cores. Neither q is asserted to exceed every input base; the inversion does not require it. The full-core normalized deficiency is approximately 0.0002713056 and its unique forced terminal base is 3685, composite.

Replay: python3 e5-mixed-last-block.py (SymPy). This is an exact bounded-family exclusion, not a general restriction on mixed successors or a solution of the original problem. The near-threshold cores are not claimed to be weird; an actual equality at E5 would require separate direct verification.
