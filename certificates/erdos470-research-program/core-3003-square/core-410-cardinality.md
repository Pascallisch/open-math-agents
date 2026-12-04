# A dense set of primes near 3003² supplies the actual excess

Put V=3003²=9018009, S=σ(V)−V=9017190, γ=819, K=S−13=9017177, Y=2K and L=V+7. Every odd weird multiple of V has at least **412 fresh prime bases**, including at least 411 above K. In arbitrary rank it has at least **two fresh primes exceeding Y=18034354**. More precisely, whenever it has k≥15 fresh primes in (K,Y] with span at least 832, it must have at least two fresh primes larger than

    F(k)=[S Kᵏ−2L+1]/γ.

Consequently either at least 217 fresh primes exceed Y, or at least two exceed F(193). The director suggested the larger central margin and supplied the general divisor-row predecessor argument. The paired donor count below gives the margin and the two-exterior-prime consequence at arbitrary exponents. [Previous 409-prime threshold](core-pair-repair.md) · [Director's original rank-410 extremal ceiling](extremal.md) · [Integer replay](check-core-410-cardinality.py) · [Receipt](core-410-cardinality.txt)

## Starting at the actual squared core

Let k≥15 chosen fresh primes in (K,Y] have least p and greatest r with r−p≥832. Let B be their product with any positive exponents. Write A for the proper-divisor subset sums of V. The [exact core check](core-pair-repair.txt) gives [7,S−7]⊂A, largest gap three, and the missing values precisely 2,5,6,S−6,S−5,S−2. The set of all divisor sums of V contains A and V+A. It represents every multiple of γ up to L, since V−S=γ, both S and V are divisible by γ, and the first and last small holes are not multiples of γ.

Begin with all divisors of V as coins, and the two additional coins p,r. Their subset sums have a central interval [L,T−L] with T=σ(V)+p+r. Indeed the intervals translated by p and r from [7,S−7] join, since r−p≤K=S−13. The same is true after translation by V. The resulting two intervals join as r−p≥V−S+13=832. They cover [p+7,r+σ(V)−7]. The unshifted upper interval [V+7,σ(V)−7] and the (p+r)-shifted lower interval [p+r+7,p+r+S−7] join this middle since p≤Y<σ(V)−13. Their union covers the required [L,T−L].

Its width plus one is p+r−832≥2K, so append every other chosen prime as a coin. Their sum makes the available width plus one at least kK−832>4Y. For each chosen prime v now append v times the proper divisor list of V with one removed. That list has largest gap at most four by the sorted-coin gap formula. Thus each new set of shifts has gaps at most 4Y and extends the same central interval. This processes the entire first degree in the chosen primes without duplicating a coin.

## Every remaining divisor row, including repeated powers

Process in increasing order the remaining divisors m|B. They are composite and m>K²>V+13. When m is reached every earlier row u times the proper divisor list of V has been added. The current interval width plus one is at least

    S Σ_{u|B, u<m}u + V−2L+1 = S Σ_{u|B,u<m}u − V−13.

Write s=ω(m). Removing one copy of each distinct prime dividing m supplies s separate preceding divisors of size at least m/Y. Also choose any two prime factors a,b of m with multiplicity. For each chosen prime t absent from m the divisor mt/(ab) is strictly smaller than m, since ab>K²>Y. These k−s divisors have size at least mK/Y². Their new prime t distinguishes them from one another and from all the single deletions. Therefore

    (S/m) Σ_{u|B, u<m} u ≥ sS/Y + (k−s)SK/Y²
                            = (s+k) S/(4K) > 4.

Since m>V+13, the existing width plus one is at least 3m. The scaled row mA has gaps at most 3m and extends the central interval. Once all such rows have been added, append the coins Vu with 1<u<B, u|B. Each is at most VB/3, comfortably below the current width Sσ(B)−V−13. We now have the complete proper-divisor list of VB, and its sums contain [L,s(VB)−L]. The low multiples of γ are still present. The largest gap is at most γ because all the original full V coins remain available up to L, the middle is full, and the upper end reflects the lower. There was no exponent restriction in this construction.

## Processing other primes and the final unbounded prime

Set W=VB. Append any remaining fresh prime q≤F(k) with its full exponent. Its initial proper list has maximum gap Δ≤γ, and

    qΔ ≤ S Kᵏ−2L+1 ≤ s(W)−2L+1.

For each exponent j≥1 the new proper-divisor sums from Wq^(j−1) add the offsets q^(j−1)(qA_W+{0,W}), where A_W consists of the proper sums of W. The two real spans overlap since qs(W)>W, so the gaps in qA_W+{0,W} are at most qΔ. The previous width plus one is at least q^(j−1)[s(W)−2L+1]. Thus each join extends the actual central interval to the full proper-divisor total while leaving all low γ-multiples, and the maximum gap continues to be at most γ. The same fixed floor F(k) suffices for every appended base because the core grows.

For any weird multiple, earlier checks prohibit increases in the four exponents of V. Take a minimal nondeficient divisor containing V whenever the chosen inputs are taken from its support. If no fresh prime remains after the interval construction, its positive excess is represented. It is a multiple of γ. Below L this follows from V; otherwise it lies in [L,s(N)−L] since s(N)−E=N≥L. The same argument applies to any already nondeficient constructed prefix. In proving the conditional result for a larger weird multiple, one can instead start with its specified chosen B and stop at the first nondeficiency after appending its other primes: a perfect or semiperfect divisor lifts, and the remaining one-prime argument only requires W deficient.

Suppose just one final fresh prime P of arbitrary size remains. Then W is deficient, and its proper divisors represent every multiple of γ up to s(W). Those below L come from V, the center is full, and larger ones follow by reflection in s(W), itself a multiple of γ. Write w=W/γ and h=(2W−σ(W))/γ≥1. Since I(W)≥I(V)>5/3, h<w/3. For an abundant WPᵉ the saturated index gives P<2w/h.

If h=1 the divisors of W represent all coefficients 0,…,2w−1 in γ units. The proper list supplies 0,…,w−1 and including W gives w,…,2w−1. Put D=2w−P>0. The excess divided by γ is D(1+P+⋯+P^(e−1))−1. Use coefficient D−1 on the unscaled row, D on each later row through exponent e−1, all within the displayed bounds. All divisors used are proper in WPᵉ.

If h=2 then P<w and P−1≤w−2. If h≥3 then P<2w/3≤w−h. Thus for every h≥2 the proper W rows supply each integer digit from zero through w−h≥P−1. Their multiples at P⁰,…,Pᵉ attain every coefficient up to (w−h)σ(Pᵉ) by interval induction in base P. The target is below that endpoint by the identity E(WPᵉ)=s(W)σ(Pᵉ)−W[2Pᵉ−σ(Pᵉ)]. Hence no single final prime can yield weirdness. This proves the stated conditional two-prime bound F(k).

## Consequences for the actual support

The 409-prime theorem already guarantees at least 409 fresh primes above K. If at most 216 exceed Y then at least 193 lie in (K,Y]. Their span is at least 832, because any 832 consecutive integers lie in four intervals of length 210 and contain at most 192 residues coprime to 210. The conditional conclusion gives at least two primes greater than F(193)>Y. Thus every odd weird multiple of V contains two primes above Y, with the stronger stated alternative.

Finally suppose there are only 410 fresh bases. The extremal theorem bounds each by 79216035 and puts at least 409 of them above K, with the possible smaller one at least 6011741. At least 250 of those above K are at most Q=9120000; otherwise the necessary reciprocal mass could be at most

    1/6011741 + 249/K + 160/Q < γ/(2V).

The strict reverse is required by I(N)>2 and the product of the prime saturations. These 250 chosen primes lie in (K,Y] and have span at least 832. The conditional bound gives two primes above F(250), already much larger than 79216035. This contradiction excludes the rank.

## The same construction at the final prefix

Let W₀ be any final failed prefix of the actual two-prime repair of a minimal nondeficient divisor containing V. Put K₀=s(W₀)−13. At most one remaining prime is at most K₀, all exceed (W₀+K₀)/3>2K₀/3, and at least 409 exceed K₀. Write t for the total remaining number. If t≤411 then d(W₀)=γ. Indeed the necessary reciprocal mass requires d(W₀)K₀/(2W₀)<t+1/2≤411.5, while at d≥2γ the left side exceeds 818 by K₀/W₀≥(S−13)/V. The positive deficiency is a multiple of γ.

Now s(W₀)=W₀−γ. The earlier argument for anchors works verbatim with W₀, s(W₀), K₀, 2K₀ and L₀=W₀+7 in place of V,S,K,Y,L. The needed facts are that the proper sums of W₀ contain [7,s(W₀)−7] with gap at most three, W₀ and s(W₀) are divisible by γ, and their gap is exactly γ. The low γ-grid up to L₀, every pair of initial intervals, and every donor bound follow as before.

If at least 217 of the remaining primes exceeded 2K₀, their reciprocal mass together with those below 2K₀ would be at most [3/2+193+217/2]/K₀=303/K₀. This is below γ/(2W₀). Therefore at least 193 of the 409 high primes lie in (K₀,2K₀], span at least 832, and force two remainder primes greater than F₀=[s(W₀)K₀^193−2L₀+1]/γ. This exceeds K₀².

The other at most 409 primes have total reciprocal mass at most 409.5/K₀−350460/[K₀(K₀+1890)] by the same reduced-residue proof as the initial threshold, allowing one small prime and the 408 largest possible remaining weights. If none is small, the same majorant holds by treating the least as that permitted small prime. Since K₀=W₀−832, its distance below γ/(2W₀), multiplied by K₀², is at least

    350460(1−1890/K₀)−340704 > 9000.

The two primes exceeding F₀ contribute less than 2/K₀². This contradicts abundance. Thus every final stalled prefix already has at least 412 remaining primes, at least 411 of them exceeding K₀≥9017177. Every odd weird multiple of V would have at least 416 distinct prime factors including its four core primes.

## A completion by two unbounded primes must return to deficiency 819

Let W be a prefix reached after the preceding anchor construction, with [L,s−L] in its actual proper sums, largest gap at most γ and all γ-multiples up to L. Assume W≥10000γ(L+γ), as is automatic on the displayed anchors. Suppose an odd weird multiple of W adds just two fresh blocks pᵃ,qᵇ, p<q. After any successful complete single-block fold the remaining single prime is excluded by the preceding grid lemma. Put w=W/γ, h=(2W−σ(W))/γ. Deficiency of W is necessary; otherwise its positive excess or perfection already supplies a representation.

The ordinary fold and abundance imply p>w−h−(2L−1)/γ and h<4w/p. Since I(W)≥I(V) and W is large against L, h≤4. A single actual coin doubles the range of the ordinary fold. If d(W)+2L−1≤p≤s−2L+1, reserve the coin p, append it to the old center and then append W. The p-scaled proper W list with the coin one removed has largest gap at most p(γ+1). This fits the new width plus one precisely when γp≤σ(W)−2L+1. These steps work at every exponent j, reserving pʲ, adjoining Wp^(j−1) and then the pʲ-scaled list with one removed. The old total s(Wp^(j−1))≥p^(j−1)s(W) permits the same three comparisons after scaling. Since w is much larger than L and h≤4, the two size assumptions on p hold. A two-prime failure therefore forces

    p>2w−h−(2L−1)/γ>5w/3,      h≤2.

At h=2 one has p<2w and q<5w/2 since 1/p+1/q>1/w. The following uniform estimate for powers uses Δ for the proper-divisor gap of the original W. For v a fresh prime set J_v=max(Δ,d(W),vΔ−σ(W)). Then

    Δ(Wvⁱ) ≤ v^(i−1) J_v   for every i≥1.

The offsets vA+{0,W}, A the original proper sums, have maximum spacing at most max(W,vΔ−W). Indeed while scanning each interval [va,vb] between successive elements of vA, the offset va+W subdivides it if its length exceeds W. Beyond the last element of vA the remaining interval has length W. At exponent i these offsets are scaled by v^(i−1), and the previous span is at least v^(i−1)s. Overlapping translates preserve the previous maximum gap. Separated ones produce a gap at most v^(i−1)max(W−s,vΔ−W−s). This proves the estimate. In particular J_p≤2γ and J_q<W/2+2γ.

To reach a full center on Wpq, append the two coins p,q and W to the proper W list. Their sizes fit successively since p,q<5w/2 and p>5w/3≫d(W)+2L. Now append p times the proper W list without one. The required γp≤σ(W)+q−2L+1 follows from p<2w and q>2L+2γ. The resulting coins are exactly the proper divisors of Wp together with q. Attach q times the proper Wp list without one, of spacing at most q(J_p+1)≤q(2γ+1)<s(Wp)+q−2L+1, then the coin Wp. It fits the previous width (1+q)s(Wp)−2L+1. These are all proper divisors of Wpq.

Raise the p exponent with Wq as the base. Its first offset gap is at most pJ_q because the spans overlap, and pJ_q<q s−2L≤s(Wq)−2L. Raise the q exponent afterwards with Wpᵃ as the base. Its first offset gap is at most q p^(a−1)2γ<3γpᵃ<s(Wpᵃ)−2L, using q/p<3/2. At all subsequent exponents the same span bounds scale. Thus all proper middle sums are represented, and the target multiple of γ is represented at every positive excess. This excludes h=2.

The remaining case has h=1. In particular W is square, since σ(W) is odd. Any odd exponent among the previously absorbed inputs excludes such a completion. Also p≥2w+1 since Wp is nondeficient for p≤2w−1 and the one-prime γ-grid represents every positive excess there. If W=W₀B with coprime factors and d(W₀)=γ as well, put w₀=W₀/γ. The exact return obeys

    B−(2w₀−1)s(B)=1.

It follows that B is square, gcd(B,σ(B))=1, and B cannot consist of one fresh prime power because then its prime base would equal 2w₀. The exact stationary return with all even earlier exponents and two unbounded terminal primes remains open.

## Separation throughout the stationary pair, independently of both exponents

Let W₀ be the earlier deficiency-γ prefix from which the enlarged fringe was made, s₀=W₀−γ and L=W₀+7. Thus proper W₀ sums have gap at most three, whereas W has the enlarged center, gap at most γ and deficiency γ. Keep the scale assumptions above and p<q. A remaining weird pair requires

    q > p s₀+σ(W)−2L+1,        1 ≤ p−2w < 2w/s₀,       q<p².

In particular the ratio of the two remaining primes exceeds 9017190 already at W₀=3003². Here are both stages of the proof.

First suppose γq≤σ(W)+p s₀−2L+1. Prepare the coins consisting of all divisors of W and p times the proper divisors of W₀. Start with proper W, add p and W, then p times the remaining proper W₀ list with one removed. These steps preserve the center because p>2w≫d(W)+2L, p<4w, and 3p≤σ(W)−2L+1. The total T=σ(W)+p s₀ is large enough to add all qʲ copies of this bag through exponent b since qγ≤T−2L+1. Their valuations distinguish the copies. The resulting bag is D=Div(H)∪p C with H=Wqᵇ and C=Div_proper(W₀)·Div(qᵇ). Its total is σ(H)+p c where c is the sum of C. It has center [L,total−L] and maximum gap at most γ.

For clarity, the following overlap argument will be reused. If a bag of this form has the stated center, add pʲ times D without its unscaled C at each j=1,…,a−1. Removing coins of total c increases the maximum gap by at most c, by the sorted-coin gap formula. The earlier total is σ(H)(1+⋯+p^(j−1))+pʲc. The shift gap pʲ(γ+c) therefore fits whenever pγ≤σ(H)−2L+1, which holds here since H≥Wq. At each intermediate p power the earlier C and the new Div(H) without C complete that divisor row without repetition. At the last power pᵃ only pᵃC was used, so every selected coin is proper. Any abundant H would itself be semiperfect by the single-fresh-prime result. For a weird completion H is therefore deficient, putting E(Hpᵃ) below σ(H)(1+⋯+p^(a−1)), well inside the attained upper endpoint. The usual low grid covers a target below L. This excludes γq≤σ(W)+p s₀−2L+1 and in particular gives q/p>s₀/γ.

Next suppose only q≤p s₀+σ(W)−2L+1. The preceding restriction makes q≫2L+γp, since s₀>2γ². We construct the full divisors of Wpᵃ together with the extra coins q,qp,…,qp^(a−1), maintaining the center. At first add p and W to the proper W coins, followed by p times the proper W₀ list without one. Its spacing is at most 4p and the previous width is σ(W)+p−2L+1. In particular all divisors of W and p times every proper divisor of W₀ are now included.

At fresh degree j=1,…,a we first include pʲ times the proper W₀ divisors (just accomplished at j=1). At j>1 this group's gap is 3pʲ, covered by the earlier width because σ(W)≥3p+2L. The accumulated total is then at least σ(W)(1+⋯+p^(j−1))+pʲs₀. The next coin p^(j−1)q fits by the assumed upper bound on q. Finally add pʲ times the full W divisors excluding the proper W₀ list. The full W list has gap γ at deficiency γ, and removing these coins increases the gap to at most γ+s₀. Before adding this last group we already have all q,qp,…,qp^(j−1) as well. The pʲs₀ contribution cancels exactly in the width comparison, which reduces to γp≤σ(W)+q−2L+1. This holds by the preceding large lower bound on q. The procedure uses every full Wpᵃ divisor exactly once. Its auxiliary q-coins correspond to C=Div(p^(a−1)).

Apply the preceding overlap argument with H=Wpᵃ and q in place of p. Its hypothesis qγ≤σ(H)−2L+1 follows from q≤p s₀+σ(W) and p,w≫s₀, with σ(H)≥pσ(W). For example p>2w≥10000s₀ and σ(W)>10000γs₀ make γ[p s₀+σ(W)]≤pσ(W)/2. This again represents the excess at every pair of positive exponents. Thus q>p s₀+σ(W)−2L+1. Saturation imposes (p−2w)q<2wp, which gives the claimed bounds on p−2w and q.

The largest gap of the proper W sums must be exactly γ. If it were at most γ−1, the reserved-p fold would succeed since (γ−1)p<2(γ−1)w(1+1/s₀)<σ(W)−2L+1. Only the inherited gap between s₀ and W₀, or its reflection, can have length γ; the other base gaps there have length at most three and the center is full. Thus there is no proper-divisor sum of W strictly between s₀ and W₀. In particular no absorbed fresh prime t is below W₀. For 11≤t≤s₀−6, add t to the represented W₀ value s₀+1−t. For s₀−5≤t≤s₀, add the old coin 13. A prime between s₀ and W₀ is already a witness. A fresh 5 is also excluded because s₀−4 is present by reflection. This proves a support restriction at every stationary normalization, while the remaining two-prime case at unbounded W remains open.

## Five exceptional rows at a singleton smaller prime

Keep the stationary hypotheses and let the integer N=Wpᵃqᵇ be minimal nondeficient among divisors of the putative weird input that contain V. In particular N/p and N/q are deficient. Write u=p−2w, g=2w−1=p−u−1 and w₀=W₀/γ. Here w=11011 times an odd square coprime to three because W is a square with its original 3-exponent two and 11011=V/γ. Thus w≡1 modulo three. The positive odd u cannot be one, since that would make p divisible by three. Hence u≥3 and q<(p−u)p/u<p²/3. The standing scale and the earlier low fringe give

    γu+2(L+γ)<p,       q>p s₀+σ(W)−2L+1>819p+L.

In fact u<2w/s₀<p/s₀, s₀≥9,017,190, and p>2w≥20000(L+γ). These inequalities require no comparison between u² and p.

First take a=1, leaving b arbitrary. Write H=E(N)/γ. The hypothesis that N/q is deficient gives E(N)=q E(N/q)+σ(Wp)<σ(Wp), so 0<H<g(p+1). To study the sums of all W divisors choose a symmetric subset of the sums of the proper divisors as follows. Up to s₀ use the proper W₀ sums, with maximum spacing three. From W₀ to L use W₀+{0,1,3,4,7}. Include the entire [L,s(W)−L] and the reflections of the preceding lower values in s(W). Form the union with its W translate, using the separate coin W. In this selected set the only five gaps longer than three all have length γ. Their upper endpoints are γz for

    z ∈ Z = {w₀, w−w₀, w, w+w₀, 2w−w₀}.

In particular all multiples of γ from zero through σ(W) occur as full W divisor sums, as was also proved by the grid lemma. Extra sums of actual divisors can only assist.

If H has remainder at most g upon division by p, the quotient is also at most g and both digits, in γ units, are obtainable from the two disjoint rows of Wp. Otherwise H=pz−j with 1≤j≤u and 1≤z≤g. For z outside Z there is a represented integer y=γz−k with 1≤k<γ, since the endpoints of this γ-cell are represented and the entire cell cannot be one of the five gaps. Use py from the scaled row, leaving c=kp−γj in the unscaled row. For 1≤k≤409 one has L≤c≤409p≤s(W)−L. For 410≤k≤818, W+L≤c≤818p≤σ(W)−L. All these comparisons follow from p>γu+2(L+γ) and 2W=γ(p−u). Thus H=pz−j with z in Z is necessary.

To restrict H further, use each selected y and the actual unscaled interval [L,s(W)−L]. The ordinates py+[L,s(W)−L] can fail to meet across at most five internal gaps because 3p≤s(W)−2L+1. Each uncovered internal interval has length less than γp<q. Inside [0,σ(Wp)] the two outer fringes have respective lengths L and W+L, also less than q. Thus at most seven integer intervals, each of diameter less than q, are left uncovered. If E(N)≥10q, translate the target by λq for the eight distinct λ=0,1,3,4,7,8,9,10. Each λ is obtainable from the W₀ divisors in the new q row, disjoint from both old rows. The eight translated targets lie in [0,σ(Wp)], pairwise separated by at least q, so at least one belongs to the attained intervals. This would represent the excess. Hence E(N)<10q. For the other four values z≥w−w₀, the contrary E(N)=γ(pz−j)>γp²/3>10q follows at once from p>20000(L+γ), u<p/s₀ and w=(p−u)/2. We have proved

    E(N)=γ(pw₀−j),      1≤j≤u.

This used only N/q deficient as the minimality condition. For c=u+1=d(Wp)/γ, exact multiplicativity gives

    H=(2wp−cq)(1+q+⋯+q^(b−1))−c.

Its first coefficient is a positive integer since H>0. If b≥2 then H≥q+1−c>p w₀, contradicting the displayed formula. Consequently b=1. In this case (u+1)q=p(2w−w₀)−k for some 1≤k≤u. The last step excluding all b≥2 was supplied by the director.

## Finite exponent list for the stationary pair

The scale and two deficient immediate divisors also bound both exponents when a≥2. Let J=(p−u)(p−1)−u q. It is a positive integer, because the saturated index of Wpᵃqᵇ is larger than two. For any nonnegative exponents i,j the exact normalized excess, multiplied by (p−1)(q−1), equals

    J pⁱqʲ − g(p^(i+1)+q^(j+1)−1).

Applying this identity to the deficient N/p and N/q respectively gives

    J < g[p/qᵇ+q/p^(a−1)],       J < g[p/q^(b−1)+q/pᵃ].

When a≥4 and b≥2 the first bound is at most p²/q²+q/p²<1. When a≥3 and b≥3 the second yields the same contradiction, using q>p s₀ and q<p²/3.

If b=1, exact saturation of p gives

    E(Wpᵃq)/γ=(gp−u q)(1+p+⋯+p^(a−1))−(q−g).

The first coefficient is positive. Were a≥4, the same formula at exponent a−1 would be positive since p²>q. This contradicts the deficiency of N/p. If a=2 then d(Wp²)/γ=u(p+1)+1<q². Saturating q gives a positive integer times 1+q+⋯+q^(b−1) minus that deficiency. At b≥4 lowering b by one still gives a positive result. Hence b≤3. Altogether the stationary pair has only six possible exponent patterns, independently of rank and heights:

    (1,1), (2,1), (3,1), (2,2), (2,3), (3,2).

These are necessary conditions. None is asserted to have a weird solution.
