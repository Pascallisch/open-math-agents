# Odd-rank squarefree excess two: 2-adic minimum synchronization

Nonexistence I, 7 December 2026. This is a necessary condition from the exact physical equation σ(N)=2(N+1), not an existence claim. Prior project work includes the global coprime support and rank floors in `rank-floors-squarefree-and-odd.md`, unrestricted-rank reciprocal cost in `rough-shift-graph.md`, paired-support minimum ties in `compare-cross-blocks.md`, and a conditional general-height 2-adic sign decomposition in `local-prime-power-row-spectrum-audit.md`. The present elementary specialization has no pairing hypothesis; no primary-source novelty claim is made.

Let N=∏_{i=1}^k p_i be odd and squarefree with actual E=2 and k odd≥3. Put

    e_i=v₂(p_i+1),  m=min_i e_i,  T=∑e_i,
    h=min(m,T−1−m) ≥1.

Since σ(N)=∏(p_i+1)=2(N+1), v₂(N+1)=T−1. The parity of k gives

    N+1=1−∏[1−(p_i+1)].

Every cross term has 2-adic valuation at least 2m, so reducing the preceding identity modulo 2^min(2m,T−1) yields

    ∑_{i=1}^k (p_i+1)/2^m ≡ 0 (mod 2^h).                       (1)

In particular the number of inputs attaining the minimum m is even. Indeed only those terms are odd and h≥1. Thus every odd-rank squarefree E=2 support whose minimum successor valuation is attained an odd number of times is impossible, including all odd-rank supports with a common value of v₂(p+1). All statements are unrestricted in the sizes of the primes.

For a stronger conditional count, assume k≥m+2, every input outside the minimum class has e_i≥2m, and every minimum-class prime obeys

    (p_i+1)/2^m ≡ u (mod 2^m)

for the same odd u. Then h=m, and (1) forces the number of minimum-class inputs to be a positive multiple of 2^m. In particular k≥2^m. This is a support-conditional rank restriction, not a general lower bound or an exclusion of all squarefree E=2 inputs.

## Physical obstruction to weakening the total valuation

The project's actual 35-prime squarefree strictly primitive abundant Lucas–Carmichael control is recorded in `general-proof-frontier.md` and `check_lucas_control.py`. Every input there satisfies p+1|N+1, the input is coprime to σ(N), and its true positive excess is explicitly represented. Independently evaluating its given prime list gives

    k=35,  min v₂(p+1)=1,  number attaining the minimum=10,
    ∑v₂(p+1)=106,  v₂(N+1)=7.

It passes the even-minimum condition and every individual p+1|N+1 divisibility, but fails the full equality v₂(N+1)=∑v₂(p+1)−1 by 98. Its actual excess is the large number recorded in the source, not 2. This genuine control shows that the new parity test or all individual successor divisibilities cannot substitute for the simultaneous physical divisor-sum equation.
