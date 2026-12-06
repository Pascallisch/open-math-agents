# Audit: nonunitary trimming at very small relative index gain

Let N be odd, M|N proper, d=2M−σ(M)>0, E=σ(N)−2N, T=N/M and θ=I(N)/I(M)−1. No unitary assumption on M is made. The index increases strictly with any exponent increase, so θ>0, and direct arithmetic gives

    θ=(d+E/T)/(2M−d).

## Local costs and the product bound

At an overlapping prime p whose exponent changes from a≥1 to a+b, b≥1, the local multiplicative index gain minus one is exactly

    x=(1−p^(−b))/(p^(a+1)−1) ≥ (2/3)p^(−a−1).

At a fresh prime p^b, its local gain is p^−1+⋯+p^−b≥p^−1. Since I(N)/I(M) is the product of all local factors 1+x, every individual x≤θ. If J is the number of overlap primes and

    κ=J+Σ_{fresh p} b,
    W=∏_{fresh p}p^b ∏_{overlap p}p^(a+1),

then W|N and

    N≥W≥(2/3)^J θ^(−κ).                                  (1)

The fresh contribution has exponent b because each fresh prime itself is ≥1/θ; the overlap contribution costs one regardless of b. If θ<2/(3√N), (1) rules out κ≥2. Since M is proper, κ≥1; hence κ=1. The only possibilities are a fresh singleton prime or a single overlapping prime with arbitrary positive increment.

## Least possible relative gain

For any odd N, let Q be its largest full prime power. Every proper divisor lies in some one-step deletion N/p, so the minimum of I(N)/I(M)−1 over all proper divisors occurs at such a deletion. If p^a||N, the gain is

    1/[pσ(p^(a−1))].

Since p^a≤pσ(p^(a−1))<(3/2)p^a, the minimum lies in [2/(3Q),1/Q]. This index statement does not require the deficient-M hypothesis; it remains applicable when all proper M are deficient.

## The remaining overlap case

Suppose κ=1 arises from an overlap: M=A p^a, N=A p^(a+b), with p∤A and a,b≥1. Set

    K=2A−p(2A−σ(A)).

Exact subtraction of divisor sums gives

    K p^a σ(p^(b−1))=d+E.

K cannot be zero: pσ(A)=2A(p−1) would imply p|A. Put B=d+|E|. Since K is a nonzero integer,

    p^a σ(p^(b−1))≤B,
    σ(A)=Kp^a+(p−1)d≤pB,
    p^(a+b)≤pB.

Thus A≤pB, p≤B, and N≤p²B²≤B⁴. The signs of K and E cause no issue in the upper bound, since |K|p^a≤B.

Consequently, if N>B⁴ and M>(3/2)B√N, the overlap alternative is impossible. Indeed d≤M gives

    θ≤B/(2M−d)≤B/M<2/(3√N),

so κ=1 by (1), and the only remaining possibility is N/M equal to a fresh singleton prime. This is a conditional extraction theorem; it does not show that a divisor satisfying the threshold exists.

## At most one overlap at cubic scale

Set Δ=d+max(E,0)/T≥1 and C=3Δ/2. Then θ=Δ'/(2M−d)≤Δ/M, where Δ'=d+E/T≤Δ. Suppose two distinct primes p,q overlap. Their old exponents a,b≥1 and the local-gain lower bound imply

    p^(a+1), q^(b+1) ≥ M/C.

Writing A=M/(p^a q^b), multiplication of these inequalities gives

    A²p^(a−1)q^(b−1)≤C²,     A≤C.

Dividing, e.g. the first lower bound by p^(a−1) and using the product bound, yields p≥A√M/C^(3/2), and similarly for q.

A is deficient because A|M and M is deficient; hence 2−I(A)≥1/A. Also, with v=min(p,q),

    I(M)−I(A)≤2[(1+1/(v−1))²−1]≤8/v

for v≥3. Since 2−I(M)=d/M, it follows that

    1≤Ad/M+8A/v≤CΔ/M+8C^(3/2)/√M.

If M>1000Δ³, Δ≥1 makes the right side less than

    3/2000 + 8(3/2)^(3/2)/√1000 < 0.467,

a contradiction. Thus at most one prime of M can overlap N/M, even if any number of fresh primes are also added. This is distinct from the stronger M>(3/2)B√N and N>B⁴ conditions, which force the complement to be a single fresh prime.
