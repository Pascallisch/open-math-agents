# Uniform 3-adic digit: rank obstruction and sharpness

Let s≥1 and suppose an odd squarefree N=∏_{i=1}^k p_i solves σ(N)=2N+2 with every p_i≡1 mod 3^s. Then

    k ≡ 2 (mod 2·3^(2s−1)).

If every (p_i−1)/3^s has the same nonzero residue a mod3, then

    k ≡ 2+2·3^(2s−1) (mod 2·3^(2s)).

The second restriction is sharp for the local 3-adic unit equation, at every higher precision: for each k in that class and each a=1,2, there are k **pairwise distinct 3-adic units** p_i all congruent to 1+3^s a mod 3^(s+1), solving ∏(p_i+1)=2(∏p_i+1) exactly in Z₃. This makes no primality or integer-realization claim.

## Independent derivation

As N is odd, σ(N)=2(N+1) is divisible by four. The k factors p_i+1 are all even, so k≥2. Modulo 3, p_i=1 gives 2^k≡4≡1, so k is even. Write p_i=1+3^s u_i and put

    F=∏(p_i+1)−2∏p_i−2.

Modulo 3^(2s), the product expansion gives

    F = (2^k−4) + 3^s(2^(k−1)−2)Σu_i.

The linear term does not independently force the constant to vanish: factor the displayed expression as

    F ≡ (2^(k−1)−2)(2+3^s Σu_i) (mod 3^(2s)).

The second factor is a 3-adic unit. Hence 3^(2s)|(2^(k−1)−2), equivalently 2^(k−2)≡1 mod 3^(2s). The order of 2 modulo 3^(2s) is 2·3^(2s−1), by the elementary lifting-the-exponent identity. This proves the first assertion, including k=2.

Write k=2+2·3^(2s−1)t. The constant term divided by 3^(2s) is t mod3: from 2^(k−2)=4^(3^(2s−1)t), (4^(3^j)−1)/3^(j+1)≡1 mod3. The linear term vanishes modulo 3 after division, all degrees ≥3 have valuation ≥2s+1, and the quadratic coefficient satisfies 2^(k−2)−2≡−1 mod3. Therefore

    F/3^(2s) ≡ t−Σ_{i<j} u_i u_j (mod 3).

In the uniform nonzero digit class, k≡2 mod3 and Σ_{i<j}u_i u_j≡binom(k,2)a²≡1. Thus t≡1 mod3, proving the second congruence.

## Exact lifting

Assume t≡1 mod3. Fix k−1 pairwise distinct 3-adic units in the required class. Put A=∏_{i<k}(p_i+1), B=∏_{i<k}p_i. For any starting p_k in that class, the previous congruence gives F≡0 mod 3^(2s+1). As k−1≡1 mod3,

    (A−2B)/3^s ≡ −a (mod 3),

by the first-order expansion; in particular v₃(A−2B)=s. The exact linear solution

    p_k=(2−A)/(A−2B)

differs from the starting value by an element of 3^(s+1)Z₃, so lies in the same class. It is a unit. To ensure it differs from the preceding factors, vary one chosen factor inside its class: the implicit derivative dp_k/dp_i is a 3-adic unit, congruent to −1 mod3, so the analytic equalities p_k=p_i and p_k=p_j (j≠i) cannot hold identically. A finite union of their zero sets cannot fill the 3-adic open ball. Thus a distinct choice exists.

The script `three-adic-uniform-rank-check.py` gives exact pairwise-distinct finite-modulus controls for s=1,2,3, both nonzero digits and precision 2s+7, as well as t=0,1,2 obstruction checks. See `three-adic-uniform-rank-check.txt`. It tests local units only, not prime factors of an actual N.
