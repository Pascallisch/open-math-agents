# A rational-threshold rough-tail transfer

Nonexistence I, 7 December 2026. The director supplied the E942 two-virtual-base observation. The general sufficient conditions and the three-virtual-base large-p consequence below are an independent reconstruction. The weighted convex first-crossing lemma is the director's and is audited in `convex-block-crossing-audit-terra.md`; its Nielsen/Cook antecedents are recorded there. This note gives necessary bounds, not solutions of the actual shifted equation.

Let A,B,c be positive integers, A<B, and let an odd integer Q=p^aM with p prime, p∤M, satisfy

    Aσ(Q)=BQ+c,   Aσ(Q/p)<B Q/p,   p∤B,   p(B−A)>B.             (1)

The middle inequality is the actual marked-prime deletion condition at the same Q; it is not inferred from abundance alone. Suppose every prime of M is at least L≥3. Put α=Ap and β=B(p−1), so β>α. Choose integers h≥1 and C≥2 with

    C^(2^h) ≥ α(L+1)^h,
    C^(2^h−1) ≥ (L+1)^h,                                        (2)
    (L/(L−1))^h · [C^(2^h)−1]/[C^(2^h)−3] < β/α.               (3)

Then

    p^a < C^τ(M).                                                (4)

For proof, saturating p and all blocks of M crosses B/A. Order the actual M-blocks by the slopes of the convex block lemma and take the first crossing. Equality at a prefix is impossible because α is divisible by p while β and the prefix product are not. The actual marked deletion in (1) implies the divisor p^(a−1)R is below B/A for every prefix R. If K=α σ(R)−βR>0 at the crossing, then

    p^a < α σ(R)/K ≤ α σ(R).                                    (5)

Suppose there is no prefix certificate α∏σ(r_i^{b_i})+1≤C^{D_i}, where D_i=∏_{j≤i}(b_j+1). A crossing in at most h blocks is impossible by (3). Take the first h reference bases equal to L. Their actual σ-factors dominate termwise. For D_h≥2^h, D_h−1≥[(2^h−1)/h]∑_{i≤h}b_i. The two separate inequalities in (2) imply α(L+1)^{∑b_i}≤C^{D_h}; both are needed for arbitrary heights. After those h positions use reference bases C^{D_(i−1)}−1. The no-certificate assumption and σ(z^b)≤(z+1)^b then make every actual log-σ prefix dominate its reference prefix. Convex tangents and Abel summation bound the actual tail index by the reference index, which is strictly below the left side of (3): the first h saturations contribute at most (L/(L−1))^h, and the infinite later tail at most (C^(2^h)−1)/(C^(2^h)−3). This contradicts the crossing.

A certificate prefix therefore exists. At the crossing use (5) directly; if earlier, freeze it and apply the weighted block lemma to the remaining first-crossing suffix. The certificate lifts to α σ(R)<C^{D_cross}, and (4) follows. The finite actual shift c enters through the exact equation and the deletion hypothesis; it has not been replaced by an independent nominal excess.

## Exact E942 complement

Suppose 104σ(Q)=105Q+157 and all prime bases of Q are at least 317. A pure prime power would give p|(104−157)=−53 by reduction modulo p, impossible. With at least two bases, each marked deletion is strict:

    104σ(Q/p)−105Q/p = [157−104σ(Q/p^a)]/p <0,

because Q/p^a has a prime base ≥317. Also p∤105 and p>105, so (1) holds for every block. For h=2 set

    C_2=ceil[(104p·318²)^(1/4)].

At the minimum p=317, C_2=241 and 241³>318², establishing (2); C_2 is nondecreasing. The exact worst-case gap in (3) is

    105·316/(104·317) − (317/316)²·(241⁴−1)/(241⁴−3)
      =7925546707965/86761083507013838 >0.

The threshold β/α increases and the reference tail decreases with p. Thus every block obeys p^a<C_2^τ(M), and since C_2<58p^(1/4),

    a/τ(M) < 1/4 + log(58)/log p.                               (6)

For p≥11018, h=3 is also valid with

    C_3=ceil[(104p·318³)^(1/8)].

At p=11018, C_3=50, 50⁷≥318³, and the exact margin in (3) is

    69413410682718663/12610705022499031497854272 >0.

Monotonicity again covers all larger p. Since 104·318³=3344372928<16⁸, C_3<17p^(1/8), giving

    a/τ(M) < 1/8 + log(17)/log p.                               (7)

These asymptotic coefficients are uniform in the cofactor's rank and heights, conditional on an actual exact complement Q. They do not bound rank or prove a solution or nonexistence. With a uniform 317 floor, h=4 fails the saturation test even at β/α→105/104, so it cannot be obtained from this particular fixed-floor envelope alone.

## Arbitrary odd primitive abundant inputs, p≥17

The director's two-virtual-block argument also gives a bound with no roughness hypothesis. Let N=p^aM be odd strictly primitive abundant, p≥17, p∤M, and set C=ceil[(36p)^(1/4)]. Then

    p^a < C^τ(M),     a/τ(M)<1/4+log(3)/log p.                 (8)

Sort the actual M-blocks by the weighted lemma's slopes. Replace each of the first two actual prime bases r by min(r,5), keeping its height. At most one of these virtual bases is 3, so their combined saturated index is at most (3/2)(5/4)=15/8, and each geometric sum is at most 6^b. A crossing cannot occur before both blocks have been used. The integer C satisfies C⁴≥36p and C³≥36, so the two-height calculation D−1≥(3/2)(b_1+b_2) gives the needed reference σ-product bound, as in (2). Subsequent reference bases are C^{D_prev}−1. At p=17, C=5 and the exact margin is

    32/17 − (15/8)(624/622) = 7/5287 >0.

As p increases, the physical threshold 2(p−1)/p increases and the reference tail decreases, so the same contradiction applies. Primitivity supplies the physical deletion inequality; no claim follows for arbitrary nonprimitive abundant N. A cofactor with fewer than two blocks cannot reach the crossing under these same saturation bounds, so there is no omitted one-block case.

Since 36^(1/4)=√6<5/2 and p≥17 implies p^(1/4)>2, C<3p^(1/4), proving the logarithmic estimate in (8). More sharply, C²≤p for every prime p≥53: for p≥64 this follows from (√p−1)^4≥36p, while C=7 for p=53,59,61. Hence

    2a<τ(M),  equivalently a≤floor((τ(M)−1)/2),  for p≥53.      (9)

For a fixed complementary height profile, (8) gives a≤floor(τ(M)/4) once p is sufficiently large. The classical fixed-rank finiteness results still apply separately; (8) is an explicit marked-height relation, not a new assertion that fixed-rank primitive abundance has finitely many inputs.

## Arbitrary marked p: a uniform vanishing ratio

The director's fixed-h clipping argument gives a stronger unrestricted-rank conclusion:

    sup_{odd strictly primitive abundant N=p^aM} a/τ(M) → 0 as p→∞.  (10)

For a fixed h, the prior explicit odd-deficient rank separation in `nonexistence/fixed-shift-bounded-rank.md` gives I(R)≤2−η_h for every odd deficient R with at most h bases, where

    η_h=[2^(h+3)(h+1)]^(−4^h).

Take L=1+ceil(8h/η_h). At any actual initial h-block prefix R of M, strict primitivity makes R deficient. Replace each base r by min(r,L), preserving its height. The reference index is at most I(R)(L/(L−1))^h≤2−η_h/2. The factors can be clipped individually even if virtual bases repeat or are composite. For p≥64/η_h the saturated 3-style marked threshold 2(p−1)/p is at least 2−η_h/32.

Set C=ceil[(p(L+1)^h)^(1/2^h)]. If additionally p^(2^h−1)≥(L+1)^h, then C^(2^h−1)≥(L+1)^h, while C^(2^h)≥p(L+1)^h holds by definition. The first h reference σ-products are dominated using these two inequalities, and subsequent virtual bases C^{D_prev}−1 contribute a tail at most (C^(2^h)−1)/(C^(2^h)−3)≤1+η_h/16. Thus the full reference is at most (2−η_h/2)(1+η_h/16)<2−η_h/32, contradicting the actual first crossing unless a prefix certificate exists. The physical deletion and convex suffix lemma then give p^a<C^τ(M). If M had fewer than h blocks, the bound I(M)≤2−η_h and p≥64/η_h would make N deficient, so no missing short-cofactor case remains.

Consequently, under the two explicit p conditions above,

    a/τ(M) < 2^(−h) + log[2(L+1)^(h/2^h)]/log p.              (11)

Taking each fixed h and then p→∞ proves (10). This is not a direct corollary of fixed-total-rank finiteness: the rank and all heights of M may vary with p.

An explicit, deliberately loose rate follows. Set H=log p≥400 and choose the largest h≥1 with h2^h≤√H/10. Write m_h=2^(h+3)(h+1). The elementary bounds

    log m_h≤4h,   log(L+1)≤7h4^h,
    4h4^h≤H/(25h),   h log(L+1)≤7H/100

imply p≥64/η_h and p^(2^h−1)≥(L+1)^h. Maximality of h gives 2^(−h)<20(h+1)/√H, while the second term in (11) is at most [1+0.7h]/√H. Since h≤(1/2)log_2 H,

    a/τ(M) < 23[1+(1/2)log_2(log p)] / √(log p),  log p≥400.    (12)

This quantitative version uses the existing explicit project rank gap and the director's new clipping transfer; no priority claim is made for the bound or asymptotic without further literature review. It concerns strictly primitive abundant inputs, not the existence of odd weird numbers.
