# Removing the large coprime cofactor in the three-prime denominator case

Let h be odd and deficient. Write d(h)=2h−σ(h), I(h)=σ(h)/h and f_k(h)=1/k+Σ_{a|h,a≤k}1/a. Suppose h has some divisor k with f_k(h)>2 and no proper divisor of h has any such failure. For a violating k=pᴬqᴮzᶠ with three distinct ascending primes p<q<z and p≥864, let C be the full part of h on primes below p. Then **h=Ck, C<p, and 0<d(h)<d(C)∈{4,5}**. This is a restriction on a minimal failure of an auxiliary inequality. Its hypotheses include neither abundance nor weirdness of h.

Here is an independent reconstruction of Team Nonexistence's reduction, using the director’s independent proof of Shnoudi’s integer classification to remove its last cofactor. Write D=d(C). Minimality makes h the lcm of its divisors at most k, because that lcm preserves f_k. Every divisor of h is deficient. For a proper divisor Z of h, the difference from any coin b|Z to the sum of the divisors of Z below b is at most d(Z), by writing f_(Z/b)(Z)≤2. In particular the first prime divisor of any such Z>1 is at most d(Z)+1, and d(Z)≥2. Put T_Z(v)=Σ_{a|Z,a>v}1/a.

### Bounding the small core

Let c=h/k. The normalized sum kΣ1/a over divisors a>k of h outside the multiples of k is strictly below d(c)/c. Indeed the whole tail above k is strictly less than (1−kd(h)/h)/k by f_k(h)>2, and its part on multiples of k is (I(c)−1)/k. We have I(h)>2−1/k. Saturating each of the three k-primes gives I(c)>2−2(1/p+1/q+1/z)>2−6/p. The same saturation gives this first inequality for CW, the full part coprime to k, where every W-prime exceeds p. To check the strict correction, the terms of degree two in ∏(1−1/v), less the cubic term, exceed 1/(pqz), and k≥pqz.

Equivalently the normalized missing mass above k is the sum of b/c over divisors b<c of h outside the divisors of c. The row b=p^(v_p(c)+1)t with t|Z=c/p^v_p(c) contributes pT_Z(p). Thus T_Z(p)<6/p² and I(CW)−I(C)<6/p². In particular every W-prime exceeds p²/6. Using q,z≥p+2 gives I(C)>2−6/p since 8/[p(p+2)]>6/p².

In fact C≤p−2. The bound for T_Z excludes all C-divisors in (p,p²/6] and allows fewer than six in (p,p²]. The full part B of C on primes at most p/6 is ≤p by multiplying those factors one at a time across p. If C>p there must be a prime r of C above p/6. When B≥6, starting at r and multiplying factors of B must likewise cross p in the forbidden interval. Thus B<6. Every pair of distinct remaining bases gives a divisor in (p,p²], so at most six bases remain. As B is deficient, I(C)≤(2−1/6)/(1−36/p)<2−6/p for p≥864, a contradiction. C is odd and coprime to p. Consequently 2≤D<6, Dp/6<C≤p−2; here C>1 follows already from I(C)>2−6/p.

### The missing interval

For any prime r|W, no divisor of k lies in [rD/σ(C),rC). For each divisor a>1 of k consider the missing divisors (k/a)rv with v|C. Above k their normalized mass is yT_C(y) with y=a/r. It is less than d(c)/c≤D/C by the preceding bound. For y<1 it is yI(C). For 1≤y<C it is at least both y/C and 1−yD/C; the second bound follows from f_t(C)≤2 at the largest divisor t≤y of C. Hence it is at least 1/(D+1)>D/C. The interval's left endpoint exceeds one because r>p²/6 and D/σ(C)>1/p. Also r≤k by the lcm condition and k>rC by this missing interval and coprimality.

Moreover q<4p². The p-row above gives I(CW)−I(C)<D/(Cp), using its sharper budget D/C. Saturating p gives I(CW)p/(p−1)<2+2/(p−1)−D/C<2−2/p². If q,z≥4p², their joint saturation is at most 1/(1−1/(2p²)), contradicting I(h)>2−1/k.

Write t=pᴬqᴮ. Consecutive divisors of t have ratio at most max(p,q/pᴬ)<4p by merging successive q-rows of the p-powers. Such rows either overlap in range or the next begins at most q/pᴬ times the previous maximum. The corresponding bound at k is max(p,q/pᴬ,z/t). If W>1, its missing interval forces a consecutive ratio greater than G=Cσ(C)/D>p²/36. Hence z>tG. Also each r|W satisfies r>tσ(C)/D; otherwise t lies in the missing interval or the divisors of t would span it with a consecutive ratio exceeding G.

### Reduction to an identical deficiency

The complete z-power of h is zᶠ because z>t and h equals its generating lcm. Put V=h/zᶠ. Grouping the divisors in f_k(h) by their z-exponent gives

    zᶠ(f_k(h)−2)=f_t(V)−2
        +(zᶠ−1)[zI(V)−2(z−1)]/(z−1)
        −Σ_{j=1}^F zʲ T_V(tzʲ).

The middle term is less than 2/z by I(V)I(zᶠ)<2. Let H be the lcm of the divisors of V at most t. Then 2−ε<f_t(H)≤2 for ε=2/z<72/(tp²). Since all W-primes exceed t, H=Cp^αq^β with α≥A and β≥B. Saturation gives D/C<2/p+2/q+ε (the cross term absorbs 1/t). Hence D≤3. Also q<3p²/5, since otherwise D<2−4/p+10/(3p)+72/p³<2. The normalized H-mass above t apart from multiples of t is <D/C+tε<5/p.

If β>B, then q≤pᴬ and A≥2 by the lcm definition. For q≤p²/5 the divisor p^(A−1)q^(B+1) uses normalized mass p/q≥5/p. For q>p²/5 the row p^(A−2)q^(B+1)v, v|C, gives yT_C(y)≥1/(D+1) at y=p²/q between 1 and 5. Thus β=B. If α>A the row p^(A+1)q^(B−1)v likewise forces q/p>C, whereas D<2C/p+2C/q+Cε<2−4/p+2/p+72/p³<2. Hence H=Ct. All divisors of H below C divide C; therefore H(f_t(H)−2)=D−d(H) is an integer of absolute value <2Ct/z<2D/σ(C)<1. It follows that d(Ct)=D=d(C).

The first prime of C is ≤D+1≤4. Thus 3|C; at D=3 the odd divisor sum makes C a square, so 9|C. In either case λ=2C/D−1 is an integer congruent to −1 modulo 3 and p/3<λ+1≤p−2. The identical deficiency gives t−1=λ(σ(t)−t), hence σ(t)≡1 modulo 3.

Set U=1+p+…+p^(A−1), V'=1+q+…+q^(B−1), x=p−λ−1 and y=q−λ−1. Expanding the last equality gives the positive integer

    J=λ(λ+1)−xy=x/V'+y/U.

In particular V'|xU and U|yV'. If A≥3 and B≥2, the right side is <1: for q<2p use 2/3+2/p, otherwise use 1/3+3/5. If A≥3 and B=1 then U>q>y, impossible. For A≤2 one has xU<q² so B≤2. If A=1 and B=2 then V'>xU. Thus only (1,1),(2,1),(2,2) remain. At (1,1), (p−λ)(q−λ)=λ²+λ+1. Every prime divisor on the right is 1 modulo 3 by the order of λ, since 3 itself is excluded. This forces 3|p. At (2,1), σ(p²)σ(q) is 0 or 2 modulo 3. At (2,2) the integer λ+1 satisfies (1) of the [rigidity theorem](result.md), impossible for distinct primes. This proves W=1.

### No surplus powers

The preceding missing-row argument also applies when a k-prime v occurs to a higher exponent in h than in k. Use divisors a>1 of k with gcd(a,v)=1: the row (k/a)vw, w|C, is available and none of its members is a multiple of k. Again [vD/σ(C),vC) contains no such a. With W=1, saturation gives D<2C/p+2C/q+2C/z.

If p has a surplus power, both q,z exceed pC and the last bound is <2. If q has a surplus power, q>pσ(C)/D and z>qC. Therefore D<2+2(C+1)/q<2+12/p, so D=2. Now q>p(C−1), and D<2−4/p+2(C+1)/(p(C−1))<2. If z has a surplus power then z≤t by the lcm condition. The p row forces z>pσ(C)/D, so the left endpoint of the z interval exceeds one. The divisor t is in that interval or the t-divisors span it with ratio above G; the t-mesh is <4p<G. This excludes every surplus power.

Finally h=Ck and C<p. At coin C the gap in h is d(C), giving 0<d(h)<D. At D=2 the proper-divisor sum σ(C) is even, as is d(h) by coprimality. At D=3 minimality forces 3|C, hence 3|h and 3|σ(C), which gives 3|d(h). Both contradict the strict interval. For D=4 one therefore has d(h)=2. For D=5 the core is an odd square; it cannot contain 5 by the same divisibility argument, so its first prime is 3 and 9|C.

The concentration argument, missing-divisor interval and three-prime reductions are Team Nonexistence's. The director independently reconstructed the estimates and independently reproved Shnoudi’s classification used at the last two-square case. The deficient five and four cores and the lower-prime cases remain open. This result does not assert that an odd weird number itself has this shape.
