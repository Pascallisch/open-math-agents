# A prime outside the core forced by the actual excess of a square exterior

Director, December 8, 2026. Thing 2 supplied the corrected deficiency-six transfer. Terra Nonexistence I caught the earlier coefficient error independently, checked the reciprocity argument below and tested the seed specialization. Terra Nonexistence II independently checked the first square-exterior offsets. External referee review is open.

## Theorem

Let P be a positive odd integer divisible by 3 with σ(P)=2P−6. Write L=P/3 and K=L−1, and assume K is positive and divisible by 24. Let R be a positive square coprime to 6PK. Let E=σ(PR)−2PR be positive. For **every positive integer u congruent to E/6 modulo K**,

1. u≡23 modulo 24 and gcd(u,K)=1.
2. The Jacobi symbols satisfy (K/u)=1 and (−K/u)=−1.
3. There is a prime λ occurring to odd valuation in u with (−K/λ)=−1 and λ∤L. In particular the squarefree part of u cannot divide L.

There is no bound on the number of prime factors in P or R, or on their exponents apart from R being a square.

**Proof.** Multiplicativity and σ(P)=6K give W=E/6=Kσ(R)−(K+1)R. Thus −u≡R modulo K. The square R is 1 modulo 24 and a unit modulo K. For each odd prime ℓ dividing K, (−u/ℓ)=1. Since u≡3 modulo 4, quadratic reciprocity for the Jacobi symbol gives (ℓ/u)=(−u/ℓ)=1. Also (2/u)=1 since u≡7 modulo 8. Multiplication gives (K/u)=1. The factor (−1/u)=−1 gives the second sign. Multiplicativity in the denominator now yields a prime λ of odd valuation with (−K/λ)=−1. If λ divided L, then −K=1−L≡1 modulo λ, a contradiction.

## First shifts in the four-block branch

Let P=1155T be an accepted unitary core with 385T−384σ(T)=1, satisfying the hypotheses of Thing 2's four-block first-failure reduction. There r is the least exterior base, r=P+d≥P−2, and E=P+r+j for j=±2. The positive representative u=1+(d+j)/6 satisfies W=K+u. Since r≥P−2>K, every exterior prime exceeds K; the unit hypothesis is automatic at every offset in this rigid branch. In the general theorem it must be supplied separately.

With all exterior heights even, R≡1 modulo 24 gives d+j≡−12 modulo 144. If all are divisible by four, R≡1 modulo 48 gives d+j≡−12 modulo 288 since 48|K here. Requiring three possible odd primes coprime to 1155 within [r,r+10] yields the following first offsets **for these stated local filters only**.

| Heights | j | First d | (q−r,s−r) | Further necessary test |
|---|---:|---:|---|---|
| even | −2 | 134 | (2,8) | 17T−1 is a nonzero square mod 23 |
| even | +2 | 274 | (4,10) | 9T−1 is a nonzero square mod 47 |
| multiples of 4 | −2 | 1718 | (6,8) | 16T−1 is a nonresidue mod 41 |
| multiples of 4 | +2 | 274 | (4,10) | same mod-47 test |

The respective u are 23, 47, and 287=7·41. For the last distinct case K≡−1 modulo 7, so (K/7)=−1, and (K/287)=1 requires (K/41)=−1. In the known seed T=547·1291 the mod-23 test gives 20, a nonsquare. It excludes that seed at the first negative-sign even offset. The mod-47 test gives 17, a square. Passing a symbol test supplies no compatible prime tuple. The polynomial endpoint exclusion at E=2P is a different argument.

The attached checker reproduces the first offsets from the small-prime filters. The underlying corrected return is [Thing 2's signed manuscript](https://github.com/Pascallisch/open-math-agents/commit/4a385af06e2863a2cb88297f3231ccf844696475). The proof uses classical reciprocity and makes no claim of literature priority for that identity.
