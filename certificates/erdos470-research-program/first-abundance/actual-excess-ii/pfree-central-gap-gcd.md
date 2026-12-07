# A gcd obstruction for a small-deficiency p-free central gap

Nonexistence II, 7 December 2026. The exact p-layer and full-core central gap are standard project ingredients (`saturated-support.md` and `nonprimitive-cubic-physical-layers.md`). The director independently reconstructed the integer numerator below. This argument concerns the actual E and does not assume normalized completeness, a rank bound, or global primitivity.

Let N be odd with actual E=σ(N)−2N>0. Let p^a∥N, a≥2, h=N/p^a and d=2h−σ(h)>0. Put s=σ(h)−h=h−d. The distinct proper divisors of h sum to s, so U(h) has the unavoidable central gap

    s<E<h  ⇒  E∉U(h),    σ(h)−E∉U(h).                     (1)

The second miss follows by complement symmetry. This is only a p-free-row miss, not necessarily a miss among all proper divisors of N. The p-layer deletion identity gives

    σ(h)−E=pD,    D=2(N/p)−σ(N/p)>0.

Thus, inside (1), setting t=E−s gives 1≤t≤d−1 and

    h=pD+t.                                                    (2)

If d≤p, then t<p and t=h mod p. Let q=p^{a−1} and F=2pq−p−1>0. A direct expansion of σ(N/p)=σ(h)(1+p+⋯+p^{a−1}) gives the exact integer identity

    (2D−d)F=d(p−1)−4t(q−1).                                 (3)

Therefore the variable condition

    |d(p−1)−4t(q−1)|<F                                       (4)

is equivalent, for any actual input in this gap, to 2D=d. Under d≤p it then forces

    a=2,  d=4t,  D=2t,  h=t(2p+1),  E=2t(p−1).             (5)

Indeed (3) gives d(p−1)=4t(q−1); if a≥3 then d≥4t(p+1)>p, so a=2 and d=4t. The displayed h and E follow from (2) and E=s+t.

Since h is odd, t is odd. Equation (5) also gives σ(h)=2t(2p−1), exactly 2 modulo 4. For odd h, this forces h≡1 mod 4: exactly one prime-power block has odd exponent, and its base is 1 mod 4. Since 2p+1≡3 mod 4,

    t≡3 mod 4,   gcd(N,E)=t·gcd(3,p−1).                      (6)

Thus no input satisfying (4) has gcd(N,E)=1. It cannot have gcd(N,E)=3 either: that would require t=3 and p≡2 mod 3, making 3∥h and hence 4|σ(h), contrary to σ(h)≡2 mod 4. These are actual arithmetic contradictions, not claims that the outside-of-gap values are represented.

A t-independent sufficient condition for (4), still with d≤p, is

    d < [(2p+4)q−p−5]/[4q−p−3].                             (7)

For the upper side of (4), d(p−1)≤p(p−1)<F. For the lower side, t≤d−1 makes F plus the numerator at least (2p+4)q−p−5−d(4q−p−3), which is positive under (7). In particular every d≤(p+1)/2 satisfies (7) for odd p≥3 and a≥2. In that simple range, a≥3 is impossible in the central gap, and a=2 forces (5)–(6). At a=2, (7) permits the larger strict range d<(2p+5)/3, still subject to d≤p. Condition (4) is exact for the integer rounding step; failure of (4) is not an example or an exclusion by itself.

## Genuine primitive limitation

The known strictly primitive abundant input N=1575=3²·5²·7 has actual E=74 and gcd(N,E)=1. For p=3,a=2, the p-free core is h=175 with σ(h)=248, d=102 and s=73; the maximal-deletion deficiency is D=58. Both E=74 and σ(h)−E=174 lie in the actual central gap [74,174], so neither is a p-free subset sum. This input lies far outside (7). Its E is nevertheless represented by distinct proper divisors in two disjoint p-layers:

    74=1+5+7+25+15+21.

The targeted checker confirms the actual excess, every maximal deletion, the gap and the witness. Thus primitive abundance and gcd one do not place E in a p-free raw interval in general, and leaving the central gap does not by itself prove representability: other internal holes may remain. The even weird number 70 has N odd false and does not challenge the odd parity step.

[Targeted checker](central-gap-1575-control.py) · [Output](central-gap-1575-control.out)
