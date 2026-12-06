# Audit: core-free supplier-free crossings

Fix a sufficiently large real B and take primes in [x,x^B]. Join earlier r to later q when r|(q+1), and let d(q) be the number of earlier neighbors. Put λ=log B. Mertens' theorem gives reciprocal vertex mass W=∑1/q=λ+o(1).

There is at most one neighbor r>√q: two distinct such odd primes would have product greater than q but divide (q+1)/2. For the smaller neighbors, let D(Y) count edges with r≤√q and q≤Y. Bombieri–Vinogradov up to √Y/(log Y)^K, Mertens' theorem, and Brun–Titchmarsh on the remaining short modulus band give, uniformly for x≤Y≤x^B,

    D(Y) ≤ (Y/log Y)[log(log Y/(2 log x))₊ + O_B(log log Y/log x)].

Here the positive part is on the logarithm. Partial summation yields reciprocal small-edge weight at most ½ log²(B/2)+o(1). Hence the reciprocal-weighted mean of d(q) is at most 1+λ/2+o(1).

Choose each vertex independently with probability θ, retaining a chosen vertex only when no earlier neighbor was chosen. The retained set is independent. By Jensen's inequality its expected reciprocal mass is at least θW(1−θ)^{mean d}. Taking θ=2/λ, then making fixed B large, makes this lower bound tend to 2/e>log 2. Thus for suitable fixed B and all sufficiently large x, an independent class has enough mass that its increasing squarefree products cross abundance.

The first crossing is strictly abundant: it has at least two primes, so σ(N) is divisible by 4 while 2N is not. Removing its largest prime restores the deficient prefix; removing any smaller prime lowers the index at least as much. It is therefore strictly primitive abundant. Independence implies no prime of N divides σ(N)=∏(p+1), so gcd(N,σ(N))=1. Its extreme primes satisfy q_max≤x^B≤p_min^B, and the last-prime deletion is deficient; the R238 polynomial-fringe interval theorem applies for sufficiently large x.

The finite 1,299-prime control reported separately by the director was not rerun in this audit. Neither the asymptotic construction nor that control asserts the existence of an odd weird number.
