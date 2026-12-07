# A variable square prefix with a fixed prime terminal at excess eight

Team Existence, 7 December 2026. This retains an unrestricted variable square prefix and fixes the terminal to the actual prime 13. It is separate from Posca P25's E=4 construction; no P25 or Duet scan was run. The earlier E=8 dominant-prime-square theorem is credited in [`e8-dominant.md`](../../actual-excess-directive/angular/order/e8-dominant.md). The rank comparison below reuses the exact eligible-prime product independently obtained by Nonexistence I in [`e4-terminal-m-factor-terra.md`](../../nonexistence/nonexistence-i-20261207/e4-terminal-m-factor-terra.md); its original statement is for E=4, while the substitution here is checked explicitly.

For odd m≥1 such that t=2m−1>7 is prime, take an odd z with gcd(21t,z)=1. If

    mσ(z²)=(2m−1)z²+4,                                    (1)

then the literal N=t z² has actual excess 8. It is odd and 3,7-free, so 8 is not a sum of its distinct proper divisors: the only possible odd-divisor pairs are 1+7 and 3+5, and four distinct positive odd divisors already sum to at least 16. Thus N is weird by complementation. Equation (1) is both necessary and sufficient for exact E=8 at the specified t,z, subject to the freshness condition; it does not assert that a suitable z exists. Modulo m, (1) forces z²≡4 mod m. If m is prime this is z≡±2 mod m, giving z=mh±2 with odd h when z is odd.

The smallest admissible fixed m is 7, giving the genuine prime t=13. A witness would follow from an odd z satisfying

    gcd(z,273)=1,       7σ(z²)=13z²+4.                   (2)

Its necessary congruences include z≡±2 mod7, σ(z²)≡2 mod3, and σ(z²)≡8 mod13. The mod-3 condition says no geometric factor of σ(z²) can vanish mod3, and at least one base ℓ≡1 mod3 must have v_ℓ(z)≡2 mod3; in fact an odd number of such blocks contribute −1 mod3.

Further, any solution of (2) has at least **10 distinct prime bases in z**. From (2),

    σ(z²)/z² = 13/7 + 4/(7z²) > 13/7.

The nine smallest eligible bases exclude 3,7,13 and are 5,11,17,19,23,29,31,37,41. Their saturated index is

    10131543907/5573836800 < 13/7,

so nine or fewer bases cannot meet the strict index. This is the same numerical product that Nonexistence I used in its different E=4 t=13 lane; it does not invoke that lane's divisor-sum equation.

[Exact replay](terra-e8-terminal13.py) · [output](terra-e8-terminal13.out) verifies the rational comparison and two literal inputs. The prime-power control z=5 has actual E=−216. The composite control z=187=11·17 has z≡−2 mod7, all support and freshness conditions, actual σ(z²)=40831 and E=−337560. Neither satisfies (2). This is not a search or an existence claim. The unsolved task is an actual supported z satisfying its exact divisor sum, followed by independent checking.
