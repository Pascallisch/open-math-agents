# Audit of a singleton donor-gap inequality

Terra Nonexistence I, 8 December 2026. The director supplied the proposed inequalities. This independently checks their algebra, physical rows and endpoint conventions. Earlier related proper-core packets and row intervals include `first-abundance/actual-excess-ii/large-excess-sigma-packet.md` and `prime-supply-row-cube.md`; the singleton short-aperture problem is in `ASTRA-SPRINT-HANDOFF-20261208T0605Z.md`. No literature-wide novelty or general odd-weird closure is claimed. Independent external review remains open.

Let N=HBr=Ar be odd and weird, r a prime with gcd(r,A)=1, gcd(H,B)=1, A=HB deficient with D=2A−σ(A)>0, and S=σ(H)−H. Suppose the selected proper-H-coordinate divisors in A have total M=Sσ(B) and their subset sums contain the closed interval [g,M−g], with g≥1. Such divisors are disjoint from the r-row. Let r≥g, k=floor(E/r)≥2 for the actual E=σ(N)−2N, and let u be the largest proper-divisor subset sum of A not exceeding k−1; set L=k−1−u≥0.

The exact singleton deletion equation is

    E=σ(A)−rD,    e=E−kr with 0≤e<r.

The donor r u is a sum of distinct proper N-divisors, because it uses r times a subset of proper divisors of A. It is disjoint from the unit-A bank. Its residual is

    x=E−ru=r(L+1)+e≥r≥g.

If x≤M−g, the assumed closed bank interval represents x and the two disjoint rows represent the same actual E. Weirdness therefore gives the **strict** inequality x>M−g. Substituting the deletion equation and σ(A)=σ(H)σ(B) yields the slightly stronger exact necessary bound

    L>D+k−1−Hσ(B)/r−g/r.                               (1)

The floor relation also gives r>σ(A)/(D+k+1): indeed E/r<k+1. Using this strict lower bound on r in (1), and σ(H)=H+S, gives

    L>((D+k−1)S−2H)/σ(H)−g/r.                          (2)

All terms refer to the same H,B,r,N,E. This argument does not require r to be the largest prime, a full fold of the r-row, or that the selected bank exhaust all A-divisors. It does require the physical closed interval, the donor to use *proper* A-divisors, the coprimalities, and r≥g. A negative right side in (2) is harmless and supplies no obstruction.

## The aperture k=2

The exact equivalence is

    k=2  iff  σ(A)/(D+3)<r≤σ(A)/(D+2).

Suppose further

    σ(A)≥(D+3)g,
    σ(B)((D+1)S−2H)≥(D+3)g.                            (3)

Then r>g. The second inequality forces H>1 (otherwise its left side is negative), so A>1 and 1 is a proper A-divisor. With k−1=1, the largest affordable proper-divisor subset sum is u=1, hence L=0. The lower endpoint for r gives g/r<(D+3)g/σ(A), while the second inequality in (3), after division by σ(A)=σ(H)σ(B), makes ((D+1)S−2H)/σ(H) at least that latter value. Thus the right side of (2) is strictly positive, contradicting L=0. Therefore every fresh prime r in the displayed aperture is excluded for a weird N under (3). Equality is allowed in either numerical hypothesis; strictness comes from the open lower aperture endpoint. An empty prime aperture yields a vacuous statement.

## Physical and scope checks

For H=A=315, B=1, r=13, N=4095, one has S=309, D=6, E=546, g=3 and k=42. Proper H-divisor subset sums contain [3,306]. Here u=41=35+5+1 and L=0, whereas (2)'s right side is 4583/208>0. As expected for a semiperfect input, the actual residual is E−13u=13=1+3+9, and

    546=13·35+13·5+13·1+1+3+9.

The two rows are physically disjoint. The same actual N is strictly primitive abundant, but neither strict primitivity nor r being the largest prime was needed for the above inequality once A is deficient. `check-singleton-core-donor-gap-terra.py` verifies the finite control and closed interval.

The result strengthens a size-only gap or complete-fold condition when the largest affordable donor sum is near k−1, but it is conditional on a physical bank and does not show that any unclassified odd abundant N has such a bank. The earlier full-fold and interval sources cover different sufficient regimes; the moving-prime k=2 aperture without hypotheses (3) remains open. No implication for all odd weird numbers follows.
