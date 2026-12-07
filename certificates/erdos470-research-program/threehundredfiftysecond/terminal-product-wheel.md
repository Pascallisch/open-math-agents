# Exact odd-prime phase counts for the terminal product wheel

For a normalized terminal equation tZ−s(Z+Y+1)=c, with Z=uv, Y=u+v, gcd(t,s)=1 and s>0, let d=t−s and K=ts+dc. On an integral odd-pair candidate progression of stride 4s the product and total advance by 4s and 4d. Fix an odd auxiliary prime ℓ and count acceptable phases of the slot index modulo ℓ. Require Z≠0 modulo ℓ (the terminal primes are both greater than ℓ), and require Δ=Y²−4Z to be a square including zero modulo ℓ. A further optional mask rejects Z+Y+1≡0, when the given arithmetic excludes either terminal prime from −1 modulo ℓ.

If ℓ∤s, the product Z runs through all ℓ residues. Put α=d/s and β=−(s+c)/s in F_ℓ, so Δ=(αZ+β)²−4Z. The number B of phases passing the square condition is
```text
ℓ | d:                          B=(ℓ+1)/2;
ℓ ∤ d and ℓ | K:                B=ℓ;
ℓ ∤ d and ℓ ∤ K:                B=(ℓ+χ_ℓ(K))/2.
```
Indeed the polynomial is linear if d=0; otherwise its discriminant is 16K/s². If that is zero the polynomial is a square. For a nondegenerate quadratic with square leading coefficient the character sum is −1: after completing the square, count the ℓ−1 pairs of multiplicative factors of the nonzero constant in X²−Y². The number of its roots is 1+χ_ℓ(K), whence the count follows. The residue Z=0 passes the square condition and is removed. Under the optional successor exclusion, if t and c are both nonzero modulo ℓ remove one more (Z=c/t gives Y=−Z−1 and Δ=(Z−1)²). If both vanish all phases are excluded. If exactly one vanishes no extra removal is needed.

If ℓ|s then t is a unit and product Z≡z₀=c/t is fixed. If z₀=0 the phase count is zero. Otherwise Y advances by the unit 4d and runs through all residues. The polynomial Δ=Y²−4z₀ gives the count (ℓ+χ_ℓ(z₀))/2. Under the optional successor condition subtract one, because Y=−z₀−1 is always among the accepted phases.

This extends the [earlier prime-of-the-core product count](../threehundredtwentyninth/terminal-prime-masks.md) to all odd auxiliary primes, including divisors of s, d and K. Counts multiply over pairwise coprime periods by CRT. These are counts over a full period, not guarantees for short window fringes. An exact loop must still test integrality of the square root, parity, order and primality.

The [literal replay](terminal-product-wheel.py) checked 112266 normalized affine masks, with positive, zero and negative c and both successor settings. No longer traversal was started on this result. Planned use: choose the cheaper of product and divisor coordinates by computing actual phase volumes before a long q=5807 wheel. The product coordinate and its modular masks already occur in Thing 2's arithmetic; the new result is the general closed count, not the product inverse itself.
