# True-excess representations in physical prime-power layers

Nonexistence I, 7 December 2026. This is a conditional partial-coverage test, not a proof of semiperfectness for odd weird candidates. The exact complement-carry formulation and its longer paths are prior project work in `nonexistence/small-excess-axis-lock.md` and `nonexistence/least-prime-axis.md`. The new marked-exponent theorem supplies a<τ(M), but that is an upper bound on the actual number of lower layers, not a lower bound on carry reachability.

Let N=p^aM be odd with p∤M, a≥1, and actual excess E=σ(N)−2N satisfying 0<E<N. Let Y(M) be the subset sums of distinct literal divisors of M, including zero, and put G=σ(p^(a−1)). If there exist t,u∈Y(M) such that

    E = tG + up^a,                                                (1)

then N is semiperfect. Choose a fixed divisor subset of M summing to t in each physical layer 1,p,…,p^(a−1), and a divisor subset summing to u in the top layer p^a. The same cofactor divisor may be reused in different layers because the resulting divisors have distinct p-valuations. Since all summands are positive and their total E is less than N, they are proper divisors. In particular, if G|E and E/G∈Y(M), take u=0.

As gcd(G,p)=1, (1) is equivalent to the finite lattice test

    t ∈ Y(M),  0≤t≤E/G,  t≡E G^(−1) (mod p^a),
    (E−tG)/p^a ∈ Y(M).                                         (2)

This is sufficient, not necessary: it restricts all lower physical layers to a common digit. No normalized core, density, or infinite-layer assumption occurs.

## Actual primitive controls

For N=8925=5²·357, σN=17856, E=6, M=357, σM=576, D=2M−σM=138, a=2 and τ(M)=8. The four maximal prime deletions are deficient, as checked in `e2-almost-perfect-complement-terra.md`. Here G=1+5=6, so (1) holds with t=1,u=0 and E=1+5.

The same physical input defeats the tempting one-jump carry claim pD∈Y(M): pD=690>σM=576. Nonetheless the true excess is represented at the actual exponent 2. In the prior complement-carry notation i→j iff pj−i∈Y(M), the path is 0→115→138: both digits are 575=σM−1, an actual subset sum obtained by omitting divisor 1. The two copies occupy different p-layers, and 575(1+5)=5²D. Thus failure of the first direct jump to D does not preclude a shorter multi-step physical repair.

Conversely (1) is not necessary even for a genuine primitive abundant input. N=1575=5²·63 has true E=74, and its maximal deletions have deficiencies 6,58,47. Here G=6. In a putative 74=6t+25u with t,u∈Y(63), necessarily u≤2, and the only subset sums at most 2 are 0 and 1. Neither 74 nor 49 is divisible by 6. Yet

    74=9+5(1+3+9)=9+5+15+45

is a literal distinct-divisor representation, using unequal lower-layer digits. This is a same-E control, not an assumed odd weird example.

At E=2, condition (1) necessarily fails for every odd N: 2 cannot be a sum of distinct odd divisors. Thus it cannot close the original excess-two case by itself. The general exponent upper bound a<τ(M) also does not establish an intersection in (2), nor does it give the lower bound on a required by an eventual carry-accessibility theorem. A genuine bridge would have to exploit the exact σ-equation to force a short carry path or rule out the specific holes at the same E.
