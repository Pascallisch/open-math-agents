# Exact terminal prime masks at arbitrary core rank

Suppose two distinct fresh odd primes u<v complete a fixed odd core M with divisor sum S, at an exact signed difference
$$
2Muv-S(u+1)(v+1)=\Delta .
$$
Positive Δ is a deficiency. Write R=uv, W=(u+1)(v+1), and g=gcd(2M,S). If g divides Δ, all signed integer solutions of the linear equation in R,W lie in one affine lattice, with increments (S/g,2M/g). Restricting to 4|W for the odd prime pair passes to a progression of index step dividing 4, or makes it empty.

Let ℓ be an odd prime dividing M but not Δ. Unless S is an ℓ-unit there is no solution. Otherwise u,v are nonzero modulo ℓ by freshness, and their successors a=u+1,b=v+1 have product c=−Δ/S nonzero. Conversely the allowed necessary pairs of residue classes are exactly the solutions ab=c with a,b nonzero and neither equal to one. Put e=1 if c is a square in the field and e=0 otherwise. Then the exact number of permitted product residues R is
$$
\frac{\ell-3+2e}{2}.
$$
To count them, view b=c/a as an involution. If c≠1, the domain excludes a=1,c and has ℓ−3 elements. The involution has two fixed points if c is a nonzero square and none if it is not. If c=1 there are ℓ−2 elements and exactly one fixed point (a=−1). In either case the displayed count follows. The product residue R=(a−1)(b−1)=c+1−a−b determines the unordered pair {a,b} via its sum and product, so all these classes are distinct. Equivalently R must be nonzero and (c−1−R)²−4R must be a square, allowing zero.

In the natural odd-pair lattice, the R increment is an ℓ-unit, so precisely this many of the ℓ index classes survive. For any selected distinct such ℓ the necessary masks combine by the Chinese remainder theorem. The exact density over a complete period is the product of their fractions, strictly less than 2 to the negative number of primes. A finite interval may truncate this period. An extra congruence restricting the index to a new progression preserves the rate only if its step is a unit at those primes; otherwise the single forced local phase must be tested directly.

In the remaining rank-13 lane with first fresh prime 101, the step of R after the paired CRT is 4Cw/g' where g'=gcd(4Cw,m), S=2Cw and M=xm. The known gcd(2M,S)=6 makes this step a unit at each of 5, 7, 13, 101, q and r. Thus the complete-period mask bound applies to those six prime factors simultaneously. This sharpens a square-discriminant-only test, which can also admit a zero endpoint, and promises arithmetic savings without asserting that the remaining lane is empty.

Team Existence independently identified and verified the nondegenerate modulus-101 mechanism. The director extended it to an arbitrary core, gave the exact nonzero count and joint CRT form, and checked every nonzero c at 34 small prime moduli through 149 plus 7,896 exact progression classes on 1,316 actual first-lane states. The verification script in R328 generates the precise counts. [Source](../threehundredtwentyeighth/terminal-prime-mask-control.py) · [Receipt](../threehundredtwentyeighth/terminal-prime-mask-control.out).
