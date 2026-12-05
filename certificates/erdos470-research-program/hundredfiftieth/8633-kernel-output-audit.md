# Output restrictions for the normalized deficit-one equation

Suppose V is odd, coprime to 906465, and

    8633 V − 8064 σ(V) = 1.                                  (1)

Write A=8633=89·97, B=8064=2^7·3²·7, and V=K W² with K squarefree. Equation (1) gives gcd(V,σ(V))=gcd(A,σ(V))=1. Reduction modulo 8,3,7 gives V≡1 mod8, V≡2 mod3, and V≡4 mod7. Thus K≡17 mod24 and (K/7)=1. V is nonsquare, but (1) alone does not prove K is prime or that there is only one odd-exponent base.

For each odd prime power ℓ^t||σ(V), both ℓ∤V and ℓ∤A, and (1) gives AV≡1 mod ℓ^t. Therefore

    A K (W)² ≡ 1 (mod ℓ^t).

In particular AK is a quadratic residue modulo every such prime power, a necessary restriction at arbitrary rank. This gives a fixed output-character condition only if K is fixed; K varies on the unrestricted equation, so a fixed-field sieve cannot be invoked uniformly without further work.

In the conditional unique odd-exponent case V=r^a W², a odd, K=r is prime. Then r≡17 mod24 and (r/7)=1, equivalently r≡65,113,137 mod168. For each odd prime power dividing r+1, σ(r^a) is divisible by that power, and r≡−1 there, so −A must be an actual quadratic residue modulo it. In particular every odd ℓ|r+1 obeys (−A/ℓ)=1 and ℓ∤A. If 4|(a+1), then r²+1|σ(r^a); for any odd ℓ|r²+1, the order-four root r satisfies (r/ℓ)=(2/ℓ), giving (2A/ℓ)=1. These conclusions include all tail-support ranks through W.

Moreover σ(W²) is odd, while r≡1 mod8 and LTE give ν₂σ(r^a)=ν₂(a+1). Thus (1) implies the exact valuation

    ν₂(AV−1)=7+ν₂(a+1).

The local square restriction on each output prime is stronger than a single Jacobi test on the total output. In fact the latter is automatic here: if m is the odd part of σ(V), quadratic reciprocity and (1) yield (K/m)=(7/K)=(K/7)=1, and (A/m)=(−8064/A)=1 (A≡1 mod8, with (7/A)=1). Therefore (AK/m)=1 alone cannot rule out a precursor. No full unrestricted-rank contradiction or actual solution is asserted.
