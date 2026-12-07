# C9–C10: two high blocks at arbitrary actual excess

Nonexistence I independent audit, 7 December 2026. Claude Duet supplied the two-block identity and C9 deletion identity in `actual-excess-directive/evidence/duet-c10-two-blocks/README.md` and `duet-05878a3647ac-claude-duet-20261207T1716Z-result.md`. The director supplied the arbitrary-excess two-case synthesis. This note checks its constants and replaces 1/8 by 1/4. No search or external submission was performed.

Let N be odd strictly primitive abundant with actual E=σ(N)−2N>0. Let m=p^a and M=r^b be two full blocks on distinct prime bases, ordered m≤M, and assume a,b≥h≥3. Put R=N/(mM), D=(p−1)(r−1). Then

    R > (1/4) N^[(h−2)/(4h−2)].                                 (1)

All ranks and the actual excess are unrestricted. The theorem applies to a least odd weird number if one exists, but does not assert that one exists or prove semiperfectness.

The exact deletion identity at r and deficiency of N/r give E<σ(mR); deficiency of mR gives σ(mR)<2mR. C9 gives an integer K≥1 with

    MK=σ(mR)+(r−1)E < 2r mR.

Thus M²<2rN≤2M^(1/h)N, and

    M < (2N)^{h/(2h−1)}.                                       (2)

C10 gives the strict two-block inequality

    N < 2(p+r)R²M + D E R.                                      (3)

If the first term is at least N/2, then m≤4(p+r)R≤8M^(1/h)R. Substitute (2) into N=mMR to get

    R² > N^[(h−2)/(2h−1)] / [8·2^{(h+1)/(2h−1)}]
       > N^[(h−2)/(2h−1)]/16,

because h≥3. This proves (1).

Otherwise DE R>N/2. From E<2mR and D<pr≤(mM)^(1/h)=(N/R)^(1/h),

    M < 4DR < 4(N/R)^(1/h)R.

Since M≥m, M²≥mM=N/R. Rearrangement yields the stronger branch-specific bound

    R > 4^[−2h/(3h−2)] N^[(h−2)/(3h−2)]
      > (1/4) N^[(h−2)/(4h−2)],

again because h>2 and N>1. At h=3 the uniform exponent is 1/10; as h increases it tends to 1/4. The constant 1/4 is a safe consequence of this argument, not asserted sharp.

## Comparison and scope

C10 already proves an elementary N^(1/4)-scale lower bound in its fixed-small-base, fixed-excess regime, with the explicit alternative stated there; the earlier Evertse/deletion-orbit comparison has additional marked-pair or nondegeneracy conditions and an ineffective ε-loss. Those results can be stronger on their particular fixed-parameter branches. Inequality (1) instead absorbs the true E and moving p,r using the common lower height h, has an explicit constant, and needs neither bounded excess nor a supplier/nondegeneracy assumption. It is an elementary corollary of C9 and C10, not a separate graph theorem. It does not bound rank or exclude unbounded cofactors.

## Reduced rational form

The director's preferred denominator-sensitive statement also holds, with a slightly smaller common constant. Let m=p^a≤M=r^b, a,b≥h≥3, and let A,B,C be positive integers satisfying

    Aσ(mM)=BmM+C,
    Aσ(mM/p)<BmM/p,   Aσ(mM/r)<BmM/r.

Put n=mM and D=(p−1)(r−1). Then

    n < (3B)^[3h/(h−2)].                                        (4)

In particular the director's proposed (4B) bound holds. The r-deletion identity gives C<Aσ(m), and m is itself a divisor of mM/r, hence Aσ(m)<Bm. The rational C9 identity gives an integer K≥1 with

    MK=Aσ(m)+(r−1)C < rBm,
    M² < rBn.                                                    (5)

The C10 identity after reduction gives

    m < (p+r)A+DC/M < (p+r)B+DC/M.

Either m<2(p+r)B≤4BM^(1/h), or m<2DC/M and therefore M<2DC/m<2DB≤2B n^(1/h). In the first case (5) and n<4BM^(1+1/h) imply

    M^{1−2/h}<4B²,
    n<4^[(2h−1)/(h−2)] B^[3h/(h−2)]
      < (3B)^[3h/(h−2)].

In the second, sqrt(n)≤M<2B n^(1/h), hence n<(2B)^[2h/(h−2)]<(3B)^[3h/(h−2)]. These are uniform in the true shift C and other rank. As h→∞, the exponent tends to 3; this is a growth-rate statement, not a uniform bound with exponent exactly 3.

For physical N=mMR take g=gcd(σ(R),2R), A=σ(R)/g, B=2R/g and C=E/g. The gcd divides E and the two physical deletions give the stated rational strict inequalities. This conversion retains the same actual E and can improve the coarse R-only form when g is large.
