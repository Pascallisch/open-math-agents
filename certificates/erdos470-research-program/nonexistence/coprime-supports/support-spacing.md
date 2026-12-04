# Consecutive prime divisors of an odd abundant integer

Write the distinct prime divisors of N in increasing order and let P be the first. Call q a member of M if its predecessor p satisfies 4 ≤ q−p < p. For each p^e exactly dividing N let L(p,e)=−log(1−p^(−e−1)), and write L for their sum.

**Theorem.** For every odd abundant integer with P ≥ 5,

    2 ∑_{q∈M} 1/q > log(2(P−1)/(P+1)) − 2/(P+3) + L.

The right side exceeds log(4/3)−1/4>0, so M is nonempty at every rank and all prime exponents. If M is empty the saturated index ∏p/(p−1) is less than (3/2)exp(1/4)<2.

Put f(x)=(x+1)/(x−1). The identity p/(p−1)=f(p)/f(2p+1) expresses the log saturated index as log f(P) minus log f(2p_last+1), plus the sum of log[f(q)/f(2p+1)] over successive pairs. A step q≥2p+1 has nonpositive contribution. A medium step q∈M contributes less than log(1+1/q)<1/q, since 2p+1≤2q−1. A twin step q=p+2 contributes log(1+(p−1)/(p+1)²)<1/(p+3).

Let t₁<⋯<tₙ be the starts of twin steps and A(t)=1/(t+3). For P≥5 twin steps do not overlap, since among three odd numbers spaced by two one is a multiple of three. If tⱼ₊₁≥2tⱼ+5, then 2A(tⱼ₊₁)−A(tⱼ)≤0. Otherwise the steps from tⱼ+2 to tⱼ₊₁ must include a medium step (a nontwin first step that doubled would land at least at 2tⱼ+5). Choose its end q≤tⱼ₊₁. Then 2A(tⱼ₊₁)−A(tⱼ)≤A(tⱼ₊₁)≤A(q). These choices are disjoint. Summing proves

    ∑ⱼ A(tⱼ) ≤ 2A(P) + ∑_{q∈M} A(q).

This holds also for an empty twin list. The log abundancy index is the saturated log index minus L. The asserted inequality follows. The elementary inequality log(4/3)>1/4 follows by integrating 1/x on [1,4/3].

**Squarefree excess two.** If σ(N)=2N+2 and N is odd and squarefree, then

    ∑_{q∈M} 1/q > log(5/3) − log(√2) − 1/8 = 0.039252… .

For P≥5, keeping just L(P,1) gives half of log(2P²/(P+1)²)−2/(P+3), which is increasing in P; evaluate at 5. For P=3, gcd(N,σ(N))=1 excludes p≡−1 mod3 in the support, since p+1 divides σ(N). Thus 5 is absent, every other prime is 1 mod3 and no twins occur anywhere. The telescoping identity and f(3)=2 give the stronger ∑_{q∈M}1/q > L ≥ log(9/8). The same P=3 proof gives ∑1/q>L for any odd abundant N containing 3 with 3∤σ(N) and all non-3 exponents odd.

The bound locates a required pair and quantifies the combined contribution of such pairs. It does not make all squarefree supports deficient. For a coprime-index primitive abundant control, take the 22 primes 5, 7, 11, 17, 23, 31, 37, 47, 53, 71, 103, 107, 113, 127, 151, 157, 163, 173, 191, 193, 227, 233. Their product has gcd(N,σ(N))=1, index between 2.002201 and 2.002202, and deleting even its largest prime gives index below 2. Its excess is much larger than two. Twin and medium transitions refer only to prime bases dividing the same integer, and may skip primes outside the support.
