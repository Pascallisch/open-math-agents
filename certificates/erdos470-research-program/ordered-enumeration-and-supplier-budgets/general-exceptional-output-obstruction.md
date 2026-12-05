# Pure exceptional successor orders over any fixed cofactor

Let X be odd deficient, N=XU with gcd(X,U)=1, E=σ(N)−2N>0 and P⁻(U)>E. Put

    h=gcd(2X,σ(X)),  A=2X/h,  B=σ(X)/h,  m=E/h.

Then gcd(A,B)=1, h|E and Bσ(U)−AU=m. In any sufficiently distant fixed-character slice, P⁻(U)>d=sf(2EK), K=sf(N), forces U to be a square as in `high-gap-variable-excess-character.md`. In this square-tail case K=sf(X), and 2hX=h²A shows

    d=sf(A m).

Suppose the exceptional negative quadratic conductor is an odd prime v and d=v. Since sf(m)=sf(Av), the squarefree integer

    c=sf(A)/gcd(sf(A),v)

satisfies c|A and c|m. The normalized equality and gcd(A,B)=1 yield c|σ(U). Each ℓ|c satisfies ℓ≤m≤E<P⁻(U), so ℓ∤U, and ℓ≠v by construction.

If all successor exponents in the tail are powers v^b, every prime ℓ|c must be 1 mod v. For odd ℓ, a contributing block cannot have base 1 modℓ because its successor length is a unit modℓ. Otherwise the multiplicative order is a nontrivial power of v dividing ℓ−1. If 2|c, σ(U) is odd because U is square, a contradiction. Thus a pure exceptional tail is impossible whenever c has any prime not 1 mod v. In particular this holds for every exceptional v when sf(A) contains both 3 and 5: if v≠3 then 3|c and 3≢1 mod v, while if v=3 then 5|c and 5≢1 mod3. More generally, 2|sf(A) (equivalently, odd ν₂(A)) rules out the odd-conductor exceptional slice for all square tails, mixed or pure, since 2|σ(U) would be impossible. Under the present normalization with X odd and h|2X, ν₂(A) is 0 or 1, so this happens to be equivalent to A even here; it is not equivalent for an arbitrary even A.

The same argument extracts a mixed-order constraint. For each odd ℓ|c, some tail block supplies ℓ to σ(U). Its successor must be divisible by an odd prime in

    {ℓ} ∪ {odd prime divisors of ℓ−1}.

This follows by taking the base equal to 1 modℓ, or otherwise taking its nontrivial odd order. If ℓ≢1 mod v, that supplier is not pure-v. For X=40005 and v≠3, both ℓ=3 and ℓ=5 are forced. They arise either on separate non-pure-v blocks, or on one block with p≡1 mod15 and 15|(a+1). The constraints do not bound the reciprocal mass of the remaining exceptional blocks and hence do not resolve arbitrary mixed tails. A covering menu need not list every forced index when a successor has several prime factors.

The director proposed the general fixed-cofactor formulation; the 40005 pure-exception case and existing sieve dependencies are recorded in `high-gap-variable-excess-character.md`. This note verifies the mixed-order extension. No unrestricted existence or nonexistence conclusion follows.
