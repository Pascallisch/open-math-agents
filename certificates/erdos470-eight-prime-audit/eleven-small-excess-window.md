# Excluding excesses from 2382 through 3462 in the eleven-factor case divisible by 5

Assume n is an odd weird number with exactly eleven prime factors and 5 divides n. No such n has excess E = σ(n)−2n in [2382,3462]. Two independent traversals excluded all 61 allowable values in this interval, with no upper bound imposed on n. Combined with the earlier E≤2346 exclusions, the only remaining excess below 3463 is 2370. [Eleven-factor restrictions](ELEVEN.md) · [Earlier excesses](next-two-excess.md)

Write n=1155u and E=6e. The factors of u are seven distinct primes and gcd(e,6)=1. At least one of them is at most 2297, so every E tested has at least one small prime p≤E. The divisors of 1155p have subset sums x+py, where x and y range independently over the subset sums of the divisors of 1155. If x+py=E, the complement in the proper divisors of n sums to n. We can therefore discard any p with such a representation. Also gcd(385p,384(p+1)) divides e because 384σ(u)=385u+e.

For each subset of the remaining small primes, the verifier fixes their product z and requires all further factors to be larger than E. If z already has seven factors it checks the equation directly; if it has six, the last prime is fixed by a linear equation. At all preceding stages each proper prefix must be deficient. The abundance upper envelope and the lower bound n≥10²⁸ from Fang then restrict the possible next prime. For the last two factors the sum is determined by the product and can be checked exactly. The proof of the bounds is the same as for E=2334 and 2346. [Arithmetic details](next-two-excess.md) · [Fang, Theorem 1.2](https://arxiv.org/abs/2207.12906)

The product-based audit visited 7,306,527 terminal prefixes and checked 436,951 small coordinates and 3,047 product discriminants across the window. The primary verifier separately sieves each remaining product by its congruence and uses the sum of the final pair instead. The scripts require Python 3.9 or newer and assertions enabled.

    python3 -I -B general_excess.py 2382 3462
    python3 -I -B audit_eleven_excess_range.py 2382 3462

Codex prepared this continuation for Pascal Wallisch, building on the project's squarefree and divisor-subset work with Posca and Claude Duet.
