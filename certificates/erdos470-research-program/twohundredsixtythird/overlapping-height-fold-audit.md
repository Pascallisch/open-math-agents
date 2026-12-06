# Audit: lifting intervals across overlapping prime heights

The following are conditional additive constructions. Their ground sets must be actual distinct proper-divisor coins; they do not force the required fine or companion intervals and do not settle a low-excess fringe.

## Common-shift observation

If a fine ground set attains [g,U], a disjoint ground set attains [h,V], h≥1, and w is a positive integer with

    U−g≥wh−1,

then adjoining an optional w-scaled companion attains [g,U+wV]. Indeed, the intervals [g+wy,U+wy], h≤y≤V, meet or touch one another because U−g+1≥wh≥w, and the zero choice meets the first one by the same inequality. This includes equality at each endpoint.

## Right-aligned p-digit strips

Let M=Cp^b, p∤C, and suppose proper divisors of M attain [g,U]. To lift to Cp^A, A≥b, write D=A−b. If D≥b+1, let k=floor(D/(b+1))≥1 and choose k positive gaps summing to D, balanced so every gap is at least b+1 and the maximum is L=ceil(D/k). Their cumulative shifts satisfy

    0=s₀<s₁<⋯<s_k=D.

The copies p^{s_i} times the original proper-M ground coins occupy disjoint p-valuation strips [s_i,s_i+b]. Each is proper in Cp^A, including the rightmost copy: its underlying M divisor is proper. If U−g≥gp^L−1, the first copy fits. For later copies, the same inequality implies U≥gp^L+g−1, and the interval already includes the previous largest translate; this supplies at least gp^{s_i} consecutive positions before the next shift. The common-shift observation therefore gives [g,UΣ_i p^{s_i}], whose upper endpoint is at least Up^{A−b}.

D=0 needs no lift. The case 0<D<b+1 has no two nonoverlapping right-aligned full strips of this form and is not covered by this construction. For multiple primes the construction may be repeated, but each new shift inequality must hold for the then-current fine interval; choosing an order is part of the hypotheses.

## Coarse companion and one-step heights

Suppose additionally that proper divisors of C attain [h,V]. The p^s-scaled companion rows for b+1≤s≤A occupy valuations above the fine core cap and are disjoint from it and from one another. If

    U−g≥p^{b+1}h−1,        V≥(p−1)h,

the first row fits, and after inserting rows through s the width is at least

    p^{b+1}h+V Σ_{j=b+1}^s p^j ≥ p^{s+1}h.

Thus the next row also fits, and the attained interval is

    [g, U+V Σ_{s=b+1}^A p^s].

This covers A=b+1 when the stated companion seed and first-jump condition hold. The proper-C condition is essential to the top row's properness.

## Several overlapping primes

Let M=C∏p_i^{b_i}, with C coprime to the selected primes, and let the target have caps A_i≥b_i. Start with the fine [g,U] on proper divisors of M and one common proper-C companion [h,V]. Process the selected primes in an order. For prime p_i, require that its first new valuation p_i^{b_i+1}h fits the current fine interval. For every other prime q whose current cap is needed in the companion expansion, require

    V−h≥qh−1.

These inequalities allow optional q-power folds of the companion, yielding [h,Vσ(P_other)] on disjoint proper-C rows. Also require V≥(p_i−1)h; when at least two primes are processed and the displayed other-prime condition holds for all of them, this latter inequality follows automatically. Add p_i^s times the expanded companion for s=b_i+1,…,A_i. The new p_i valuation is above its previous cap, so these rows are disjoint from the current fine ground set. Subsequent primes' new valuations similarly separate their batches from all earlier batches.

The increments telescope. With P_cap=∏p_i^{b_i} and P_full=∏p_i^{A_i}, the final attained interval is at least

    [g, U+V(σ(P_full)−σ(P_cap))].

The dynamic first-jump conditions, common companion and valuation disjointness are necessary hypotheses of this certificate. The statement does not assert that they follow from first abundance. If a target excess lies in the attained interval it is represented; no conclusion follows for a target below g or beyond its upper endpoint.

## R262/R263 synthesis: at most one initially blocked overlap

Let M be odd deficient with d=2M−σ(M), fine interval length W=U−g+1, and a proposed companion fringe h≥1. Put C=Mh/W. An overlapping p^b||M fails the first companion-layer test only if

    p^(b+1)>W/h=M/C.

If two distinct overlapping primes p,q are blocked, write A=M/(p^b q^c). Their strict inequalities give

    A²p^(b−1)q^(c−1)<C²,
    A<C,       min(p,q)>A√M/C^(3/2).

Because A|M is deficient, 2−I(A)≥1/A. The same elementary two-factor estimate as in the R262 audit gives I(M)−I(A)≤8/min(p,q), and hence

    1≤Ad/M+8A/min(p,q)
     < C d/M+8C^(3/2)/√M.

If M>256C³ and d≤M/(4C), the right side is <1/4+1/2<1, contradiction. Thus at most one overlapping prime is initially blocked by this particular first-layer condition. This conclusion does not establish the companion's existence, the other active-cap spanning inequalities, or the foldability of the remaining exceptional prime.
