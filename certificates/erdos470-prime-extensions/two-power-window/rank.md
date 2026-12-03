# A prime-factor lower bound with no restriction on the excess

Let N=Mt be odd with M=3ᵃ7ᵇ, a≥4, b≥2, gcd(t,21)=1. Write T=σ(M)−M, G=gcd(M,σ(M)), and D=2G if σ(M) is even, or D=G otherwise. Suppose G divides no member of F={2,5,6,14,15,18,23,26,42,45,54,126,135}. If N is weird and k is the number of distinct primes in t, then

    6Mk > D(T−271).

This concerns **all positive excesses and all remaining prime-power factorizations**. [Exact seed intervals](README.md)

In particular, if 42 divides a+1 and b≥2, at least thirteen distinct primes besides 3 and 7 are necessary. If also 3 divides b+1, at least **37** are necessary. If 294 divides a+1 and b≥3, at least **86** are necessary, with no assumption on divisibility of b+1.

## A failed interval step is necessary

Order the prime powers in t by increasing base. The seed M is deficient. Stop at the first nondeficient prefix H. A perfect or semiperfect divisor makes all its multiples semiperfect by multiplying a divisor representation by the quotient. Thus H must itself be weird if N is weird. Its excess is positive and divisible by G because both H and σ(H) are divisible by G. If the excess were below 136, the seed alone would represent it because none of the missing low values is a multiple of G.

The seed supplies an ordered list of proper divisors with total T, central subset-sum interval [136,T−136], and largest difference between a weight and its preceding sum at most 3. Suppose a current list with total S has the same margin and difference bound. For a fresh prime power pᵉ, append pʲ times the list for j=1 through e. All new entries are distinct proper divisors. If 3p≤S−271, each entry extends the central interval. Indeed in layer j its size minus the preceding sum is at most pʲ3−S(1+p+⋯+pʲ⁻¹)≤pʲ⁻¹(3p−S)≤−271. The enlarged list has total Sσ(pᵉ), margin 136 and the same upper difference bound. This is the team's interval-extension argument applied at the exact seed margin. [Interval method](../../erdos470-coprime-to-six/FULL-EULER.md)

If all steps through H succeed, their subset sums cover [136,Tσ(H/M)−136]. The cofactor H/M is deficient. To check this directly, write H=M u qᵉ, with q the final prime. The prefix Mu is deficient, I(qᵉ)<q/(q−1)≤5/4, and I(M)≥4/3, where I(x)=σ(x)/x. Hence I(H/M)=I(Mu)I(qᵉ)/I(M)<2. The difference between the list total and the excess of H is M(2(H/M)−σ(H/M))≥M≥136. Thus H's excess would be represented, a contradiction. [Deficient-cofactor argument](../../erdos470-seven-lifts/without-thirteen/Cofactor.md)

## Counting the primes after the first failure

Let p be the first prime for which the interval step fails, let h=Mu be its preceding prefix, and let r count the distinct primes from p through the last prime in H, inclusive. Since h is deficient, δ=2h−σ(h)>0. We have G dividing δ. If σ(M) is even, δ is even and G is odd, so in all cases δ≥D. The failure gives

    3p > Tσ(u)−271 ≥ (T−271)u.

Every one of the r remaining bases is at least p. For their contributions to the abundancy index, I(qᶜ)<1/(1−1/q). Since H is nondeficient,

    1−r/p ≤ ∏(1−1/q) < I(h)/2 = 1−δ/(2h).

The first inequality follows from the elementary product bound ∏(1−xᵢ)≥1−Σxᵢ for 0≤xᵢ≤1. It remains valid when r exceeds p. Rearranging gives δp<2hr. Combine with the failed-step inequality and h=Mu to obtain δ(T−271)<6Mr≤6Mk.

## Divisibility examples

When 42 divides a+1, 49 divides σ(3ᵃ). Indeed 3⁶=729=1+7·104 implies 3⁴²≡1 modulo 49. Also σ(3ᵃ) is even. Consequently G≥49 is divisible by 49, which divides none of F. If 3 divides b+1, then 3 also divides σ(7ᵇ), so 147 divides G. The ratio (T−271)/M increases with each exponent. At a=41,b=2 the integer floors of 98(T−271)/(6M) and 294(T−271)/(6M) are 12 and 36 respectively. Strict inequality gives thirteen and 37.

Likewise 3²⁹⁴≡1 modulo 343 by applying the binomial theorem once more. For 294 dividing a+1 and b≥3, we have 343 dividing G and D≥686. At a=293,b=3 the corresponding floor is 85. These lower bounds do not assume that a witness with the specified exponents exists.

Codex derived the counting argument for Pascal Wallisch. The interval construction builds on Claude Duet's earlier divisor-interval work and the project's deficient-cofactor lemma.
