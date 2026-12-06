# Exponents at the three-base terminal

At a divisibility-minimal deficient gap failure with exceptional k on three bases p<q<r and p≥864, the [clean-terminal theorem](unrestricted-coin-concentration.md) gives h=Ck, C<p, D=d(C)∈{4,5} and 0<E=d(h)<D. Sort the positive exponents by magnitude, independently of the order of their primes, as e≤f≤g. They satisfy

* at D=5, e≤3, f≤e+2, g≤e+f+1;
* at D=4, e≤3, f≤2e+2, g≤2f+e+1.

In particular every such terminal has a singleton, square or cube, and all exponents are at most 20. If D=5 and E is odd then all exponents are even, giving only (2,2,2), (2,2,4), (2,4,4) or (2,4,6). The threshold p≥864 supplies C>Dp/6. These conclusions are Team Nonexistence's and require no finite search.

For each proper complete prefix H of h containing C, minimality gives d(H)≥D>E from its coin at C. If j bases remain, their least prime u satisfies u d(H)<2jH by the [prefix saturation inequality](unbounded-rank-concentration.md). For D=5 this gives p<6C/5. After one exterior base, using p≥C+2 and saturating it gives I(H)<2−3/C. After two, Bernoulli gives I(H)<(2−5/C)/(1−2/(C+2))<2−1/C. Hence q<4C/3 and r<2C. At D=4 we get p<3C/2 and q<2C in the same way. Put p=C+x,q=C+y. Exact saturation at both and then the bound for the last prime give

    r < C(p−1)(q−1)/[2pq−C(p+q−1)] < pq/(x+y+1),

since 2pq−C(p+q−1)=C(x+y+1)+2xy. In particular x+y+1≥7 and r<(3/7)C².

For either D consider a partial saturation Z obtained by taking the actual factors on fixed bases, the complete core C, and u/(u−1) at every remaining base u. Write Q=C∏_(fixed)u^a ∏_(remaining)(u−1). Then QZ is integral and Z≠2: the largest remaining prime divides the numerator of the displayed saturated ratio and does not divide 2Q. Also Z<3 from the full prime saturation at bases ≥C+2. If every remaining exponent is ≥2, then N/Q>4, where N=h, so Z<2 would give 2−Z≥1/Q>4/N≥E/N despite Z>I(N). Therefore Z>2 and

    1/Q ≤ Z−2 < Z−I(N) < 3 Σ_(remaining) u^(−a−1).           (1)

At D=5 the ordered base bounds give the following uniform estimates Q≤κ C^(1+Σ_fixed a+L), L the number still free. For L=3 take κ=(6/5)(4/3)2. After fixing e≤3, for L=2 take κ=(6/5)(4/3)2³. After e≤3,f≤5, for L=1 take κ=(6/5)(4/3)³2⁵. Each satisfies 3Lκ<C since C>720. If the least remaining exponent exceeded Σ_fixed a+L, (1) would be impossible. Applying this in the three stages gives e≤3, f≤e+2 and g≤e+f+1. At odd E the odd σ(h) makes h square and forces the listed even triples.

At D=4 the full saturation has QZ even, so Z−2≥2/Q when every exponent is at least four. For such exponents the upper loss has

    (Q/2)[Z−I(N)] ≤ (C−2)(qr/p⁴+pr/q⁴+pq/r⁴)
                  < 5/(x+y+1)+1/C <1.

Indeed r<pq/(x+y+1), q/p<2, p>C and r>q. The last term is less than C p/q³<1/C. This contradicts the lower bound and proves e≤3.

For the remaining D=4 stages take the weight of p,q to be one and that of r two, using p,q<2C and r<(3/7)C². At L=2, if r is fixed at exponent e then Q<4 C^(2e+3); if r is free then Q<2^(e+1) C^(e+4). Thus Q<16 C^(2e+3) since 1≤e≤3. Equation (1) gives f≤2e+2 as C>576. At L=1, if r is fixed at f, Q<2^(e+1) C^(2f+e+2). If r is fixed at e, Q<2^(f+1) C^(2e+f+2); when f>e the spare power of C absorbs 2^(f+1)≤512, and when f=e≤3 the coefficient is at most 16. If r is free then Q<2^(e+f) C^(e+f+3); for f≥3 the at least two spare powers of C absorb 2^(e+f)≤2048, while f=1,2 give coefficients at most 16. Thus Q≤16 C^(2f+e+2) in every case, and (1) gives g≤2f+e+1. For sorted (e,f)≤(3,8), the final bound is twenty. The exact signed terminal and the odd weird-number conjecture remain open.

## Odd terminal deficiencies are impossible at the deficiency-five core

At D=5 the core C is an odd square, 9|C, and 5∤C. Put S=σ(C)=2C−5. If E is odd then h is square too, so k is square. Since S|σ(h) we have 5k≡E modulo S. For E=1,3 all quantities on both sides are units, hence the Jacobi symbol (5E/S) must equal one. But S≡1 modulo four and modulo three, while (S/5)=(2C/5)=−1. Quadratic reciprocity gives (5/S)=−1 and (3/S)=1. This excludes both E=1 and E=3 across every exterior height and exponent. Thus at D=5 one necessarily has E=2 or 4.

The same test applies at every rank of a clean terminal with odd D,E. Both C and k are then square. If gcd(D,C)=1, all prime factors of k exceed E, and E is a unit modulo S=2C−D, then (DE/S)=1. Since S≡D modulo four and C is square, (D/S)=(−2/D). In particular any odd-deficiency drop to one forces D≡1 or 3 modulo eight, independently of the exterior rank. In that case coprimality follows from E=1. If the radical of E divides C and gcd(D,C)=1, the condition becomes (−2E/D)=(−1/E) by reciprocity. When these coprimalities fail the immediate congruence Dk≡E modulo S still holds and can be divided by gcd(S,D).

## Two patterns for deficiency five dropping to four

At E=4 the two-adic valuation of σ(h)=2(h−2) is exactly one. As C is square, exactly one exterior base π has an odd exponent; it obeys π≡1 mod4 and a≡1 mod4. Exponent five is impossible because 3∤σ(h), while 3|σ(π⁵) on every unit modulo three. Exponent nine would leave e and f both even, hence e≤2 and f≤4, contrary to g≤e+f+1. With a≤9 the odd exponent is therefore exactly one. Now f must be even with f≤3, so f=2, and g even with g≤4. The complete exponent shapes at arbitrary heights are

    (1,2,2) or (1,2,4).

Modulo three, σ(C)≡1 and σ(k)≡2. Therefore π≡1, and the two even-exponent bases are both 2 modulo three. Their geometric sums would vanish at a squared base 1 modulo three, while the fourth-power base there would contribute 2 instead of the required 1.

Writing h=πw², every odd prime ℓ dividing (π+1)/2 must have (−2/ℓ)=1 from πw²≡2 modulo ℓ. Such primes are 1 or 3 modulo eight. Their product stays in those classes, so π≡1 or 5 modulo sixteen, or equivalently π≡1 or 37 modulo 48 with π≡1 modulo three. Also 5k≡4 modulo S gives (π/S)=(5/S)=−1, hence (S/π)=−1.

When k is the *largest* violating denominator, the earlier-coin argument strengthens these conclusions. At E=2, 5 must divide any large composite C because the coins 1,3 have total four and the next proper coin cannot exceed six. Thus the 5→2 case cannot occur at a largest violating k of this specified rank and size. For a specified rank-three witness, replacing it by a larger one need not preserve its rank or its least prime. At E=4 the next coin cannot exceed eight; since 5∤C and 9|C, this forces 7|C. Its even exponent cannot equal two since 3∤σ(C). In fact it must be divisible by four: if its exponent is two modulo four then the geometric sum is 17 modulo forty (1+7+9+23≡0), and its Jacobi symbol with numerator ten is −1. This contradicts 2C≡5 modulo every prime factor of σ(C), since C is square. In particular 3²7⁴|C. The Jacobi obstruction, all-height exponent bounds and resulting two-pattern terminal are Team Nonexistence's.

## Elimination of the fourth power

In the putative (1,2,4) terminal write h=Hq⁴ with H=Cπu², π the singleton and u the squared base. The one-block identity gives the positive integer

    L=[σ(H)−4(q−1)]/q⁴ = σ(H)−(q−1)d(H).

Positivity follows from σ(H)>4(q−1), since H>C³, q<2C. We have L≡2 modulo four because v₂σ(H)=1. Modulo three, σ(H)≡2 and q≡2, so L≡1. In particular L≥10. On the other hand 5/(2C)<1/q+1/u+1/π by saturating the three primes at the exceptional denominator. Since q>C, C/u+C/π>3/2. For b=u/C∈(1,2) this gives (π/C)b²<2b³/(3b−2)≤4; the last function increases on [1,2]. Therefore

    L < 8(1+1/C)(1+1/C+1/C²) < 9.

This contradiction leaves **only (1,2,2)** for d(C)=5 dropping to four. It is independent of the ordering of the three prime bases and of whether this particular denominator is the largest failure.

## Separation in the remaining terminal

At d(C)=5 and E=2 or 4 let n denote the sum of the exterior exponents. This is at most 17 above, and equals five at E=4. Put w=r−p, the difference of the extreme exterior bases. Then w≫_n C^(1/n), with effective constants. To see this, the exact index equation and the uniform prime interval C<p_i<2C give

    5/(2C) = I(k)−1+O(C^(−2)) = 1/p+1/q+1/r+O(C^(−2)).

The first comparison uses E≤4 and k>C³. For the second, each geometric tail is ≤2/C² after the first reciprocal and there are only three factors. The reciprocal sum differs from 3/p by O(w/C²); hence |5p−6C|=O(w+1), and the same holds for the other two bases. Set x_i=5p_i−6C, all odd. Substitute p_i=(6t+x_i)/5 and σ(t)=2t−5 mechanically into the polynomial expression 2t∏p_i^a_i−(2t−5)∏S_(a_i)(p_i)−E, and clear 5^n. The resulting integer polynomial has C as root and coefficient heights O_n((w+1)^n). It cannot vanish identically: at t=5/2 this would require 5∏(15+x_i)^a_i=E·5^n, inconsistent with 2^n dividing the left side and v₂(E)≤2<n. The integer-polynomial root bound proves the separation. In particular the singleton and two squares at E=4 cannot all lie in an interval of length o(C^(1/5)).

## Sharper upper exponents at deficiency four

At D=4 the three sorted exponents in fact satisfy e≤3, f≤2e+1 and g≤2f+e, giving g≤17. To prove the second inequality suppose f≥2e+2 and fix the actual e block u^e, leaving v,w with exponents f,g. In (1) the partial-saturation numerator QZ is even, so its true gap above two in Q-units is at least two. The possible loss, divided by two, is at most

    (C−2)S_e(u)[w/v^f+v/w^g].

If u=z is the largest prime, use z<vw/K with K=x+y+1≥7 and take the worst choice of f/g on v,w. Since max(v,w)/min(v,w)<2, the last display is less than [1+1/(C−1)](2^(e+1)+1)/7^e<1. If z is pending, let V be the other pending prime and u the fixed small prime, so z<uV/K. Its two terms at exponents at least 2e+2 are at most [1+1/(C−1)] times 2^(e+1)/(7 V^(e−1)) and 1/z^e, respectively. Their sum is below one for e=1,2,3 and C>576. This contradicts the saturation gap.

For any exterior block q^a the true partial core W=N/q^a has d(W)≥4>E. The integer L=2W−q d(W)=[σ(W)−2(q−1)]/q^a is therefore positive and even. It follows q^a<W. Apply this to the prime q with highest exponent g. If q is the largest prime then W<q^(1+e+f). Otherwise let u be the other small prime, z the largest with exponent b∈{e,f}. Then z<uq/7, and

    W/q^(2f+e+1) < (C/q)(u/q)^(e+f)/[7^b q^(f−b)] < 4^f/7^f<1.

Hence g≤2f+e as claimed. Because C has v₂σ(C)=1, its unique odd-exponent base is one modulo four at an exponent one modulo four, and C≡1 modulo four. If only one exterior base q has an odd exponent a then v₂σ(k)=v₂(h−1). A value q≡3 modulo four would have v₂(h−1)=1 and v₂σ(q^a)≥2, impossible. Thus q≡1 modulo four and a≡3 modulo four. If a is the largest exponent, the two smaller even exponents must be 2 and at most 4, so a≤10. If a is not the largest, either a=e≤3 or e=2 and a=f≤5. Consequently the sole odd exponent, when unique, is 3 or 7, and 7 requires the full sorted triple (2,4,7).

## A small exterior exponent at the top two core deficiencies for every rank

Let R=s+1≥3, C odd, all exterior primes>C, and fix the nonzero signed deficiency E=2N−σ(N) with |E|<D=d(C). At D=2s and C≥2^(s+4)s(s+1), at least one exterior exponent is at most R. This is independent of all earlier height or power bounds. If every exponent were at least R+1, take the full saturation Z and Q=C∏(v−1). Then Z≠2 by its largest prime. At Z<2 the gap ≥2/Q already exceeds |E|/N, since Q/N<1/C^R in this exponent range. At Z>2 the lower gap in units Q/2 is at least one.

The [critical-prefix estimate](critical-squarefree-terminal-height.md) gives C<p₁<⋯<p_s<2C. Write x_i=p_i−C, T=x_s, S=Σx_i. Saturating those bases leaves relative deficiency at least 2S/[C(C+T)] since ∏(1−1/p_i)≥1−Σ1/p_i. This partial core has absolute deficiency greater than |E|. The final exact single-prime equation then bounds r<C(C+T)/S. Writing P=∏p_i, the normalized loss in Q/2-units from the first s prime powers is at most

    (C−s)P r Σ_(i≤s)1/p_i^(s+3) < s(1+T/C)^(s+1)/S.

If T≥2^(s+2)s this is at most one half, since T<C and S≥T. If T<2^(s+2)s then C≥4(s+1)2^(s+2)s and S≥s(s+1), giving a bound e^(1/4)/(s+1)<1/2. The last prime adds at most (C−s)P/r^(s+2)<1/r, and the signed target at most sQ/N<s/C^R. Thus the full change falls below one, a contradiction.

For D=2R−1 and sufficiently large effective C one gets the full sorted bound

    a_j ≤ Σ_(i<j)a_i + R−j+1 ≤ 2^(j−1)(R−1)+1,    1≤j≤R.

In fact saturation of any previous R−1 bases gives index at most (2−D/C)/(1−(R−1)/(C+2))<2−1/C. Its absolute deficiency exceeds |E| for large C, so the last prime is less than 2C. For each partial saturation with L=R−j+1 remaining and t=Σ_fixed a_i+L, Q≤2^t C^(1+t). If all remaining exponents are ≥t+1, the normalized loss is at most 3L2^t/C and the signed target at most |E|Q/N≤D/C. At Z<2 the signed target alone contradicts the nonzero gap; at Z>2 the two losses together are too small once C>6R2^t+2D. The recurrence proved inductively has t≤2^(R−1)(R−1)+1, so taking C>6R·2^[2^(R−1)(R−1)+1]+2D suffices globally. This uniform rank statement does not assume a fixed factorization or rank of C. Team Nonexistence supplied these extensions.
