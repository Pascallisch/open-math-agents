# A compulsory common factor at twice-square excess

If an odd N=3m² satisfies σ(N)−2N=2s² with s>0, then s is odd, v₃(N)≡3 modulo 8, and **5 divides both m and s**. This uses no coprimality hypothesis. Consequently 675 divides N and the excess is 50 modulo 400. Every excess 2s² with 5∤s is impossible throughout this squarefree-kernel-3 family, including excesses 2 and 18.

Let a=v₃(N), which is odd. Only the prime 3 has an odd exponent in N. Thus v₂(σ(N))=v₂(σ(3ᵃ))=1+v₂(a+1). If s is even, 2(3m²+s²) has 2-adic valuation one, a contradiction. If s is odd the valuation is three. Therefore a≡3 modulo 8 and σ(3³)=40 divides σ(3ᵃ). Reducing the equation modulo 5 gives 3m²+s²≡0. Since −3 is not a quadratic residue modulo 5 this forces 5|m,s.

No solution of this equation can be weird if s divides m. If 3 does not divide s, then both 5(s/5)² and 45(s/5)² are distinct proper divisors and sum to the excess. Their divisibility uses 3|m/s and 5|s. If 3 divides s, use the divisors 225,135,75,15 of 675, each multiplied by (s/15)². The scaled 675 equals 3s², which divides N, and their sum is 2s². In either case complementary proper divisors represent N. In particular the first possible excess 50 also cannot be weird.

More generally take N=pᵃh², with p∤h, a odd, and σ(N)=2N+2s² with s odd. When p is 3 or 5 modulo 8 the two-adic valuation forces a≡3 modulo 8. Every prime q≡5 modulo 8 dividing (p²+1)/2 must divide both h and s. Indeed p has order four modulo q and is a quadratic nonresidue there, so −p is also a nonresidue. As σ(p³) divides σ(pᵃ), such a q divides pᵃh²+s². More precisely 2 min(vq(h),vq(s))≥vq(p²+1)+vq(a+1), by the same nonresidue and lifting the exponent. At least one such q exists, because all odd prime factors of p²+1 are 1 modulo 4 while (p²+1)/2≡5 modulo 8.

The director derived the forced common prime and the two scaled divisor representations. Team Nonexistence independently checked the general local valuation and supplied its quantitative formulation. This extends the earlier [coprime-scale restriction](../nonexistence/prime-orders/cyclotomic-order.md).
