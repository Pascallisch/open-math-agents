# Audit of R376 finite-difference transfer to the 631/953² prefix

Internal mathematical audit, 2026-12-07. The transfer was proposed by the director and uses the existing finite-difference, dense-shell and cofactor-fold constructions; it is not a new existence claim for E942 or Dot approval. Sources reread: threehundredseventysixth/finite-screen-barrier.md, literature/rough-primitive-squares.md, nonexistence/dense-dyadic-divisors.md. No earlier sweep was rerun.

Fix G=317⁴·631, r=953, and choose genuine prime t,s first as in the director's full-filter CRT construction, including s=1 mod t, t,s above the earlier outputs, F=104 sigma(G r² t s)−105G r² t s−157=0 mod J, and I(315G r²ts)<2. Here J includes 19ab, 157 and the prescribed M, with a=104 sigma(G)sigma(r²) and b=105Gr². The fixed construction also enforces both coupled k=19 prefix residues and the two project gcd filters; it does not assert actual k=19.

Choose a prime d=1 mod J larger than every fixed input and filter prime. Put e=d−1. The padding primes lie in the single reduced CRT class

    u=1 (mod J),  u=−1 (mod d).

Since e is even, u^e=1 mod J and sigma(u^e)=d=1 mod J. Thus every padding block is neutral in both true input and output, preserving F=0 mod M and the two coupled prefix residues. No separate output splitting condition is imposed or follows.

The cross-coprimality argument is independent of the ordering of the padding primes. If q is any padding base, d does not divide q−1 because q=−1 mod d. If q divides sigma(u^(d−1)) for another padding base u, then either u=1 mod q with q=d, or ord_q(u)=d; both are impossible. For fixed input/filter q<d, the same prime-successor order argument excludes q from all padding outputs. Conversely choose the entire padding progression above the finite divisor sum of the fixed prefix, so no padding base divides an earlier fixed output. The fixed prefix already has both required gcd filters.

For fixed e and progression, the R376 finite-difference method only needs the prime number theorem in that one reduced class. Translate its target to the fixed positive number log[2/I(315G r²ts)]. Choose an optional long interval with index budget greater than the target. For X sufficiently large, the tiers give an attained value

    1/(4X^e) < log(I(N)/2) < 1/(2X^e),
    N=315 G r² W t s,

with all padding bases at most X and tending uniformly to infinity. Every single-copy deletion from a padding block loses more than 1/(2X^e) in log index; every fixed-input deletion has a fixed positive loss, so all one-copy deletions, and hence all proper divisors, are strictly deficient. No estimate uniform in the chosen d is needed.

The order-one tier retains ≫X/log X selected bases in [X/2,3X/4]. Let H be the product of their complete prime-power blocks and K=N/H. The dense-dyadic theorem supplies the central proper-divisor interval with g=O(X³). Its arbitrary-coprime-cofactor fold applies because sigma(H)−H grows faster than any fixed polynomial and P⁺(K)<=X eventually. Strict primitivity makes K deficient. The actual excess E(N) is positive and grows at least on the scale N/X^e, so eventually E(N)>g and E(N)>942. Moreover the exact identity

    E(N)=sigma(K)(sigma(H)−H)−H(2K−sigma(K))

places E(N) below the fold's upper endpoint. Thus E(N), not a formal proxy, is a sum of proper divisors and its complement represents N: the constructed N is semiperfect. Since E(N)=942+6F, eventual E>942 gives F>0; the constructed number is not an exact E942 witness.
