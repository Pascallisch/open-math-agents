# A core-output packet when the supplier base is in A only

Nonexistence II, 7 December 2026. Work with an actual odd square core K, D=2K−σ(K)>0, D|K, A=K/D and S=2A−1, so σ(K)=DS. Let r be an odd prime with r|A and r∤D. Write r^k∥K, B=r^k and A₀=A/B. Squareness makes k positive and even, and r∤A₀. These conclusions are physical conditions on K, not formal digit-row conditions.

Put F=σ(r^k), g=gcd(F,S), G=F/g and j=S/g. Then

    G|D|K,       gcd(G,j)=1,       G+j ≡ 0 (mod 2r),
    G+j≥2r,      G≥2rF/(F+S)>2r/(2A₀+1).                  (1)

Indeed F|σ(K)=DS, so F/g divides D. Also F≡1 and S≡−1 mod r, while r∤g; hence G+j≡0 mod r. All of F,S,g,G,j are odd, making the sum a positive even multiple of r. The bound follows because G+j=G(1+S/F) and S/F<2A₀. The actual divisor packet G is coprime to r, and can coincide with factors already known in D: it is not necessarily a new prime base. Its constituent divisors are literal divisors of K. The inference does not require an excess representation or any complete unit row.

For r=157, F|S is equivalent to G=1. In that case j is odd and j≡−1 mod 157, so j≥313. Since S=2BA₀−1 and F>B, this forces A₀≥157. In the inherited stratum (A,15)=1 and 225|K, the square-core deficiency excludes 7|K; as A₀ is odd and coprime to 157, the smallest remaining integer at least 157 is 163. Hence A₀≤156 forces G>1, and in the stated 225 stratum the same holds for A₀<163. The inequality (1) provides a quantitative lower bound for G for any A₀. No bound on A₀ or exclusion of overlap with q is proved here.

## Exact supplier avoidance at this same core

Since r|A, S≡−1 mod r. Together with r∤D this gives r∤σ(K). Therefore no full prime-power block ℓ^e∥K supplies r. If ℓ≠r and d=ord_r(ℓ), then for d>1 one must have d∤e+1; for d=1 one must have r∤e+1. Since K is odd and square, every e is even and e+1 odd, so even orders d are automatically harmless. The r-block itself is harmless because σ(r^k)≡1 mod r.

At r=157 the odd divisors of r−1=156 are 1,3,13,39. In particular a squared base ℓ²∥K must not have ℓ≡12 or 144 mod 157, the two roots of X²+X+1. At bases of order 39, such as 11 and 109 modulo 157, the corresponding full height cannot have e+1 divisible by 39. These are forbidden supplier patterns, not a claim that any such base occurs.

## Actual N and its missed rows

Let N=Kpuz with p,u,z fresh exterior primes, E=σ(N)−2N, and suppose E is missed by the proper divisors. As r|N and r∤σ(K),

    r|E  iff  at least one of p,u,z is −1 mod r.          (2)

When r|E, set M=N/r and H=N/r^k. The r-multiple proper divisors of N are precisely r times the proper divisors of M; the non-r divisors are precisely Div(H). Consequently the actual miss requires every u∈U(H) with 0≤u≤E and r|u to satisfy

    (E−u)/r is not a subset sum of proper divisors of M.  (3)

The case u=0 is the forced missing physical divisor sum E/r in M. This uses the original actual E and all non-r row choices, without assuming that M is weird. In the first-variance notation E=D(S+C), r∤D and S≡−1 give r|E iff C≡1 mod r; for r=157 this supplies the stated exterior residue alternative. When r∤E, equation (3) does not apply as written, but the unscaled full p-layer intersection condition from the program still does.

These implications do not show that (1) produces a prime not already in D, that the avoided-residue conditions are inconsistent, or that the same E is represented. In the 157 bank setup, r∤D means b=v_r(D)=0 and the inherited exact target uses d=D/(225q) and J/d=18BA₀−3L; the packet G may be used only after proving any required row disjointness. The even weird integer 70 lies outside the odd square-core hypotheses, although the physical row decomposition itself does not require oddness.
