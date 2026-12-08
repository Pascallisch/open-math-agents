# Audit: all-singleton zero-slope edge

8 December 2026, Nonexistence II. This checks the director's extension of `four-singleton-compact-band-audit.md` to Δ/P→0, using the same unitary-1155, first-bridge-failure, strict-primitive four-block physical inputs and the transferred R367 offset bound. It is an effective-in-principle finiteness argument for P in the (1,1,1,1) exterior-height case, not an explicit bound or an assertion that the branch is empty. External referee review remains open.

Use the exact polynomial F(P,x,j) from the previous audit, x=P+Δ, the corresponding rational root z of its P² coefficient, and F(P,z,j)=U(j)P+V(j). Both U and V are affine rational functions of the integer j; write u=[j]U. In this note m=3h−k², where h,k are the exact singleton early-index coefficients. The four values are 50,50,146,146; each is half the slope of F's P² coefficient (100,100,292,292). This normalization matters.

Writing F=jF1+F0, direct expansion for Δ/P→0 gives F1=−18x²Δ+O(P²) and F0=2m x P²+O(P²). Thus, for physical F=0 and Δ→∞, jΔ/P→m/9. Equivalently it follows from the previous actual-excess expansion j=m/[9θ(1+θ)]+Oη(1/P), but the exact polynomial avoids any nonuniform compact-band error. More explicitly, the errors divided by their leading terms are O(1/Δ) and O(1/P), uniform on the four fixed menus.

Let G=(F(P,x,j)−F(P,z,j))/(x−z). The division produces a polynomial with a fixed bounded rational denominator in the integer variables P,x,j. Along a physical sequence F=0 and x/P→1, so

    G+U = [U(x−P−z)−V]/(x−z) → u m/9.

Indeed jΔ/P→m/9, while j/P→0, V/P→0, and Δ/P→0. Since G+U is in a fixed discrete rational lattice even as j varies, convergence forces it eventually to equal the limiting rational number exactly. Clearing x−z gives the exact polynomial equality

    F2=U(x−P−z)−V−u(m/9)(x−z)=0.

The director's symbolic resultant script, copied as `check-singleton-zero-edge-resultants.py`, was rerun. It computes Res_j(F,F2) for each menu and factors it after x=P+Δ. Each resultant is a nonzero rational multiple of the corresponding positive linear factor 100x+419, 100x+299, 292x+635 or 292x+1427, times a polynomial whose Δ-dependent terms and P²,P coefficients are all positive. The first has positive constant; the other three have constants −244350, −16687782 and −27492210, respectively, each dominated by its positive linear-P term already at P=2. Thus for P≥2, Δ>0 no resultant vanishes, contradicting simultaneous F=F2=0. The printed exact factorizations are reproducible from the copied script.

There are four menus, so any unbounded physical sequence has a subsequence with one fixed menu. Prior R367 gives P+Δ<201Δ³, forcing Δ→∞ whenever P→∞. Either Δ/P has a positive accumulation subsequence, excluded for all singleton heights by `four-singleton-compact-band-audit.md`, or a subsequence has Δ/P→0 and is excluded above. Therefore P is bounded in the full physical four-singleton branch. No value of that bound and no complete emptiness result is derived here. The director supplied the varying-j lattice idea and resultant proof; this is a separate source and exact-resultant audit.
