# Independent bounded repeated-block replay

For 13 sigma(V)−15V=7 with V=q^a H², q>42 prime, a>=3 odd, q fresh and H rough, define B=H², S=sigma(B), Δ=15B−13S>0 and K=15B−Δq>0. Put L=sigma(q^(a−1)) and J=sigma(q^a)=qL+1. The exact equation yields

    Δ+7=K L,       15H²=K J−7q.                     (1)

For Δ<=10^7, 1<=K<=floor((10^7+7)/L) and L<=10^7+7. Since a>=3, q²+q+1<=10^7+7, so q<=isqrt(10^7+7); no exponent cutoff is assumed. The lower bound q>=103 follows from the factorwise condition: q=1 (mod 3) and q a square mod 13 leave only 43,61,79 below 103; 43 has 11|q+1 with (105/11)=−1, 61 has 31|q+1 with (105/31)=−1, and 79 has 5|q+1 although 5 cannot divide sigma(V). Hence Δ>=103²+103−6=10706.

The independent program e42-independent-roots.py retains *all* primes q>=103, without further prime or character sieving, and obtains candidate H by solving

    H² = −7q / 15  (mod J).

When gcd(15,J)>1 there can be no solution of (1), because q>42 is prime and 7q is coprime to 15. Otherwise SymPy's exact sqrt_mod returns all square roots modulo J. The program enumerates every positive root at or below floor(sqrt((Kmax J−7q)/15)), and checks K>=1 exactly. It does not require H to be rough, H coprime to q, or S to be an actual divisor sum, so its exclusion is stronger than required in this bounded range.

Replay: python3 e42-independent-roots.py. Output: 420 (q,a) pairs, 16562 formal (q,a,K) triples, 51 pairs with gcd(15,J)=1, 16 modular root classes, zero arithmetic squares. This independently matches the director's hundredthirtyfourth/e42-deficiency-inverse.py count and conclusion, using modular roots instead of looping over K and integer square roots. The result is bounded by Δ<=10^7; it is not an unrestricted nonexistence proof.
