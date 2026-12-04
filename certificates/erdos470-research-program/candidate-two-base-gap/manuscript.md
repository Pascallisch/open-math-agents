**Candidate manuscript from Team Nonexistence. Director and referee review are pending.**

# Two prime bases with unrestricted exponents

Let k=p^A q^B, where p<q are odd primes and A,B≥1. For every odd deficient h divisible by k, a strict violation f_k(h)>2 produces a proper deficient divisor U with d(U)=3 and least prime at least 5. Here d(h)=2h−σ(h) and f_k(h) is the reciprocal sum over divisors at most k with one extra 1/k. Thus a divisibility-minimal violation of the deficient maximum-gap identity cannot have such a denominator. The last section completes the small primes. The proof also gives f_(p^A)(H)≤2−2/p^(A+1) at every pure prime power, for every odd deficient multiple H. This is a partial result on the divisor subset sums used in the odd weird-number problem. Team Nonexistence's proof awaits independent review.

## Four divisors and the cofactor on smaller primes

We use the following counting observation for p≥17. Suppose X≥p², all prime bases of an odd U coprime to p are at most X, and the two intervals (p,X] and (p,p²/4] contain at most three and zero U-divisors respectively. Assume also I(U)>2−4/p, where I(U)=σ(U)/U. Let C be the full part of U on primes below p and D its full part on primes at most p/4. Then C≤p and C has at least four divisors.

Indeed D>p would give a forbidden divisor by crossing p one prime at a time, with multiplier at most p/4. If D≥4 and a prime r|C exceeds p/4, start the same crossing at r. Thus C>p forces D≤3. If D=3, every remaining C-prime must be at most p/3, since otherwise 3r lies in (p,3p] within the forbidden interval. Two remaining factors, including repeats, give a product in (p,p²/9], since each exceeds p/4 and p>16. Thus D=3 would give C≤p. It remains to consider D=1.

Let m count the distinct primes of C in (p/4,p) and n the distinct U-primes above p. Every pair of distinct medium primes has product in (p,p²], and every one of the n large primes is counted. Hence m(m−1)/2+n≤3. The medium primes are at least 5 and the large primes exceed 17. Saturating gives, according to m=0,1,2,3 respectively, upper bounds

    (17/16)^3,   (5/4)(17/16)^3,   (5/4)(7/6)(17/16)^2,   (5/4)(7/6)(11/10).

Each is strictly below 2−4/17. This proves C≤p. If C had at most three divisors, I(U)≤(13/9)(17/16)^3<2−4/17 using n≤3, another contradiction.

## A quantitative margin at every pure prime power

For every odd deficient H with p^A|H and p≥17,

    f_(p^A)(H) ≤ 2−2/p^(A+1).                                  (1)

Use the generating lcm p^A J at cutoff p^A. Every J-prime is at most p^A. The [pure-power identity](../deficient-gaps-and-repeated-primes/prime-power-reciprocal-gap.md) gives

    p^A[f_(p^A)(H)−2] = (p^A−1)[pσ(J)−2(p−1)J]/[(p−1)J]
                          − Σ_{i=1}^A p^i T_J(p^i),

where T_J(x) sums the reciprocals of J-divisors above x. Deficiency makes the first term strictly less than 2/p. If (1) fails, the sum in the second term is less than 4/p, and I(J)>(2−2/p^(A+1)−1/p^A)(1−1/p)>2−4/p. Every J-divisor in (p,p^(A+1)] contributes at least 1/p by using its preceding p-power. Each J-divisor in (p,p²/4] alone contributes at least 4/p. Apply the observation with X=p^(A+1). If a prime r>p occurred, its products with four divisors of C≤p would all be at most X, since r≤X/p. Hence J=C≤p−2.

At A≥2, deficiency of p^A J gives p^A[pσ(J)−2(p−1)J]<σ(J)<2J<p². The bracket is a nonzero integer, as p∤2J, so it is at most −1. The normalized margin is at least (p^A−1)/[(p−1)J]≥(p+1)/(p−2)>2/p. At A=1 use f_p=I(J)+2/p. If d(J)≥2 the margin is at least 2/J−2/p>2/p². If d(J)=1, deficiency of pJ forces 2J<p+1 and hence 2J≤p−1, giving the same strict comparison. This proves (1) without prime-product estimates.

## The middle range

Reduce h to its generating lcm L=p^α q^β U, with α≥A, β≥B and gcd(U,pq)=1. If q≥p^(A+1) then β=B. In the q-rows (1) and the [upper bound 2/q](../pell-orbit-and-divisor-gaps/larger-prime-power-descent.md) give

    q^B[f_k(L)−2] < f_(p^A)(L/q^B)−2+2/q ≤ 0.

For smaller q the sorted consecutive divisors of k have ratio at most p. Each row q^j times 1,p,...,p^A has this property, and its smallest element is at most p times the largest element of the previous row, by q≤p^(A+1). Merging the overlapping or adjacent rows preserves the bound. From now on assume f_k(L)>2. As in the [singleton proof](../pell-orbit-and-divisor-gaps/larger-prime-power-descent.md),

    I(U) > (2−1/k)(1−1/p)(1−1/q) > 2−2/p−2/q,
    k Σ_{t|L, t>k} 1/t < 1.

The k-multiples in that sum contribute I(L/k)−1≥I(U)−1. Each t|U in (p,k] contributes an additional ≥1/p using kt/s, where s is the preceding k-divisor. Each t in (p,p²/4] contributes ≥4/p using kt/p. The counting observation gives C≤p and at least four C-divisors. A U-prime r with p<r≤k/p would give four counted divisors by multiplication. If r>k/p, then r²>k and y=k/r<p. When y<3 use the [one-prime result](../deficient-gaps-and-repeated-primes/prime-power-reciprocal-gap.md). Otherwise at most three C-divisors are at most y, and those comprise all possible divisors of L/r up to y. The r-row and the extra 1/k contribute at most (28/15)/r≤2/(r+1), while I(L/r)<2r/(r+1). Thus U=C≤p−2.

Consider p²≤q<p^(A+1), so A≥2. Then d(U)<2U/p+2U/q<2, hence d(U)=1. Deficiency of p^α U gives p^α(2U−p)<2U−1<p², so 2U≤p−1. Saturating both prime bases now gives

    2−I(L) > 2−[2−2/(p−1)^2]q/(q−1)
           = 2[q−(p−1)^2]/[(q−1)(p−1)^2] > 1/k,

since q≥p² and k≥p²q. This contradicts f_k(L)>2.

## Close bases with extra exponents in the generating lcm

Take p<q<p². We first prove β=B. At A=1 this follows from q^(B+1)>k. If A≥2 and β>B, then p^(A−1)q^(B+1)>k contributes p/q, enough when q≤p²/4. For q>p²/4 consider all p^(A−2)q^(B+1)t, t|U, t>p²/q. Their normalized contribution exceeds I(U)−4/3>4/p, since p²/q<4 and p≥17. Both constructions are outside the k-multiples.

If α=A, all divisors outside the k-multiples are at most k because U<p<q. Then L[f_k(L)−2]=d(U)−d(L), so d(L)<d(U)<4. The value d(U)=1 cannot decrease. If d(U)=2 then σ(U) is even and divides σ(L), so d(L) is positive even and cannot decrease either. For d(U)=3, divisibility 3|U would force 3|σ(U) and 3|d(L), impossible. Thus a proper divisor of deficiency three has least prime at least 5, and the gap between its subset sums 1 and its least prime proves descent.

Suppose α>A. The row p^(A+1)q^(B−1)t for t|U, t>q/p is outside the k-multiples. If q≤4p, it contributes at least (q/p)(I(U)−4/3)>4/p. If q>4p and U>q/p, its term at U contributes q/(pU)>4/p. Thus q>4p and U≤q/p. If α≥A+2, the single divisor p^(A+2)q^(B−1)>k contributes q/p²>4/p, so α=A+1. Now 0<d(U)<2U/p+2U/q≤2−2/p, giving d(U)=1. Since p^(A+1)q^(B−1)U≤k and p^(A−1)q^B U≤k, all divisors outside the k-multiples are at most k. Hence d(L)<d(pU).

Write S_j(x)=1+x+⋯+x^j, g=d(pU)=p−(2U−1), and V=p^(A+1)U. Here g is positive even, g<2p, and d(V)=1+(g−1)S_A(p). The identity

    S_B(q)d(V) = 2p^(A+1)U S_(B−1)(q)+d(L)

gives d(V)<2p^A, since q≥pU, d(L)<g<2p^A, and S_B=q S_(B−1)+1. Thus g−1<2p^A/S_A(p)<2, giving g=2 and d(L)=1. Consequently 2U=p−1 and d(V)=S_A(p)+1.

At A=1, odd B would make σ(L) even, whereas at even B the preceding identity gives q+1 dividing p+1. Both are impossible. For A≥2 the same identity yields

    S_(B−1)(q) [p^(A+1)(p−1)−q(S_A(p)+1)] = S_A(p).

Put D=(p−1)^2−q. The bracket equals D(S_A(p)+1)−(p−1)(p−2) and is positive and at most S_A(p). Since S_A(p)+1>(p−1)(p−2), these two bounds force D=1. But then q=p(p−2), which is composite. This completes the descent.

The uniform prime-power margin, the middle-range saturation and the last integer identity are Team Nonexistence's. The reciprocal and lcm framework comes from its earlier work with the director and the literature scout.


## Effective finiteness for all remaining two-prime denominators

There is a finite decision procedure for the remaining smaller p, uniformly over A, B, q, and the original deficient h. This preliminary finiteness argument does not require evaluating its coarse bounds. The final section below closes the residual by a smaller exact enumeration.

For each R there is an effectively computable rational ε_R>0 with I(H)≤2−ε_R for every odd deficient H having at most R distinct prime factors. We recall the rational separation argument used previously by the director and Team Nonexistence. In a branch let F be the product of already fixed complete prime powers and P the set of distinct known odd prime bases whose positive exponents are still free. Unseen primes and exponents are unrestricted within the rank cap. Compare z=I(F)∏_{r∈P}r/(r−1) to 2. If P is nonempty equality is impossible. The largest prime of P divides the numerator equation and divides neither 2F nor any of the factors r−1. If P is empty and I(F)≥2, this branch has no deficient completion.

If z<2, choose M so z[1+1/(M−1)]^R<(2+z)/2. The branch in which all unseen primes exceed M has margin at least (2−z)/2. Every other completion introduces a new prime at most M, with finitely many possible branches. If z>2, choose T so I(F)∏_{r∈P}I(r^T)>2. Some exponent of a pending prime must be less than T in a deficient completion. Branch on that prime and its finite exponent. An introduction or a fixing step occurs at most R times each. Taking the least positive margin at the finitely many surviving leaves proves the effective claim. [Earlier use of the saturation method](near-small-prime-axes.md)

For 3≤p≤13 in the dense case q≤p^(A+1), the four-divisor argument still gives at most three U-primes above p. Excluding the two bases p,q, all others below p belong to a fixed list. Thus L has rank at most 2+π_odd(p−1)+3≤9, where π_odd counts odd primes only. Since I(L)>2−1/k, we have k<1/ε_9.

For q>p^(A+1), put t=p^A and L=q^B V. Violation forces f_t(V)>2−2/q. Let H be the generating lcm at cutoff t in V. Writing H=p^A J, the pure-power tail formula above has first term <2/p. Since t[f_t(V)−2]>−2t/q>−2/p, there are again at most three J-divisors in (p,p^(A+1)]. Every prime of J is at most t. Consequently H has rank at most 1+π_odd(p−1)+3≤8 and

    2−ε_8 ≥ I(H) > 2−2/q−1/t > 2−(1+2/p)/t.

This bounds t and A effectively. At fixed t, the [strict pure-power theorem](../deficient-gaps-and-repeated-primes/prime-power-reciprocal-gap.md) gives f_t(V)≤2−1/lcm(1,3,…,t) on every odd deficient V. Thus q<2 lcm(1,3,…,t) and q is bounded as well.

For these fixed t,q, the q-row formula bounds the normalized missing tail Σ_{j=1}^B q^j T_V(tq^j) strictly below 2/q. Every prime r|V in (tq,k] contributes at least 1/(tq), by using the preceding threshold tq^j. There are fewer than 2t such bases. All primes of L are at most k. Thus L has rank at most π_odd(tq)+2t, giving k<1/ε_(π_odd(tq)+2t). For each surviving k all candidate generating lcms divide lcm(1,3,…,k). Their divisors, deficiencies and exact reciprocal sums decide descent to a deficient proper divisor in finite time.

Together with the large-p theorem this bounds every possible two-prime witness at a divisibility-minimal failed gap identity by an effectively computable absolute constant. At this stage the effective procedure alone leaves a residual. The original unrestricted identity and Erdős 470(i) remain open.

## Completion at every smaller prime

The elementary argument and two finite checks below remove the p≥17 hypothesis. For every pair of odd primes p<q and all A,B≥1, f_(p^A q^B)(h)>2 at an odd deficient h forces a proper divisor of deficiency three and least prime at least five. The strict inequality never occurs at the five smaller primes p=3,5,7,11,13. A divisibility-minimal deficient gap counterexample therefore requires at least three distinct primes in every exceptional denominator, by the [pure-power theorem](../deficient-gaps-and-repeated-primes/prime-power-reciprocal-gap.md).

Use X=p^(A+1) and U=J when proving the pure margin (1), and use X=k and the original U in the dense two-prime case q≤p^(A+1). Any failure in either problem implies at most three U-divisors in (p,X] and none in (p,p²/4]. In the pure case its index is strictly greater than

    G_p=(2−2/p²−1/p)(1−1/p).

In the two-prime case its index is strictly greater than H_p=2−2/p−2/q₀, where q₀ is the next prime after p. This follows from the respective lower bounds above.

In both problems each prime r|U above p is at most X/p. This follows from the generating lcm in the pure case. In the two-prime case suppose r>k/p, and put y=k/r<p. Since k>p², this prime occurs once. If y<3 apply the one-prime collar. Otherwise there are at most three divisors of L/r below or at y, all in C, since their products with r lie in (p,k]. For 3≤y<5 the r-row and the extra 1/k, multiplied by r, are bounded by 1+1/3+1/3=5/3. For y≥5 they are bounded by 1+1/3+1/5+1/5=26/15. Both bounds are at most 2r/(r+1), since r>k/p≥q≥5 makes r≥7. As I(L/r)<2r/(r+1), this contradicts a strict failure.

### The finite list of small components

Let n be the number of U-primes above p. Every exponent e on a prime l<p in C has e≤floor(log_l p)+3, since each of its full power's divisors above p is counted through X. For each such C put X₀ equal to the maximum of p² and its complete prime powers. Let b count its divisors at most p and m count its divisors in (p,X₀]. Reject C when it has a divisor in (p,p²/4]. We also require m+bn≤3 because each of the n outside primes multiplied by any of the b small divisors gives a distinct counted divisor. Finally upper-bound I(U) by I(C) times the saturation factors of the n smallest primes above p. Keeping values greater than min(G_p,H_p) leaves exactly these pairs.

| p | Possible (C,n) |
|---|---|
| 5 | (1,3), (3,0), (3,1), (9,0), (9,1), (27,0), (81,0) |
| 7 | (15,0), (75,0) |
| 11,13 | none |

All exponents, divisor counts and fractions in this table are reproduced in the [small-prime verifier](check-small-two-prime-power-descent.py). [Output](small-two-prime-power-descent.txt)

At p=7 both C's contain 15. Its index is 8/5 and the extra 7/15 brings the normalized baseline to more than one in the two-prime case. For the pure margin at J=15 the integer 7σ(J)−12J is negative and 7/15>2/7. At J=75 the divisors 15 and 25 together contribute at least 7/15+7/25>4/7. Thus p=7,11,13 satisfy (1) and admit no dense two-prime violation.

### The pure margin at 3 and 5

At p=5, the pair (1,3) forces the three outside exponents to be one, since a square would be a fourth counted divisor. Thus I(J)≤(1+1/7)(1+1/11)(1+1/13)<G_5=172/125. At (3,0) its index is only 4/3. At (3,1) saturation gives I(J)≤(4/3)(7/6)<8/5, so the bracket 5σ(J)−8J is negative. The two divisors r,3r each contribute at least 1/5 to the missing tail. If 9|C and n=0 the same bracket is negative, and 5/9>2/5. With C=9 and n=1 use the three divisors 9,r,3r, giving 5/9+2/5>4/5. This proves (1) at p=5.

At p=3 write J for the part of the generating lcm coprime to 3. If J=1 the normalized first term is −(3^A−1)/2≤−1. If J is a single prime r, then r≥5 and 3^A≥r. The first term is −(3^A−1)(r−3)/(2r)≤−(3^A−1)/5<−2/3, since A≥2. If J has one base with exponent at least two, its index is at most 5/4<4/3, and its first two powers already give the required 2/3. With at least two bases and 3σ(J)−4J≤0, their contributions alone also suffice.

Suppose now the last bracket is positive and fewer than four J-divisors lie in (3,3^(A+1)]. There are two or three distinct bases. The smallest r≤7 because (11/10)^3<4/3. The second s≤31 because (5/4)(37/36)^2<4/3. At A≥6 the three divisors r,s,rs are counted. A third base or a repeated power would then give a fourth, since every complete J-prime power is at most 3^A. Thus J=rs. But the inequality 3^A[3σ(J)−4J]<σ(J)≤8·32=256 contradicts 3^A≥729. For A=1,...,5 enumerate every set of two or three bases at most 3^A, with every complete power at most 3^A. The [verifier](check-small-two-prime-power-descent.py) keeps the positive bracket, strict deficiency and fewer than four counted divisors, and checks the exact normalized margin. Only one eligible lcm occurs at each of A=2,3, and all five exponents pass. This proves (1) for every odd prime p. Consequently all q≥p^(A+1) are closed, independent of B.

### The dense two-prime remnants at 3 and 5

At p=5, any U divisible by 9 has I(U)≥13/9, and the extra 5/9 brings the normalized baseline to at least one. At (C,n)=(1,3) saturate all four distinct bases above 5, including q. Even the upper bound (5/4)(7/6)(11/10)(13/12)(17/16) is below 2−1/35≤2−1/k. At (3,0) the corresponding bound is 35/18<2−1/35. Thus U=3r^e, with r>5 distinct from q. Both r,3r are counted, so e≤2 since r²,r³ would both be counted if e≥3. With w=max(q,r), saturation gives I(L)<(35/18)w/(w−1). For w≥79 this is at most (35/18)(79/78)<2−1/35. Thus q,r≤73.

At p=3 even three U-divisors in (3,k] would give the entire normalized missing weight of one, so at most two exist. The empty U is excluded since (3/2)(5/4)<2−1/15. With a single base U=r^e we have e≤2. If w=max(r,q)≥37, then I(L)<(15/8)(37/36)<2−1/15, so q,r≤31. With two outside bases r<s we must have U=rs and rs>k. If r≥53 then I(L)<(15/8)(53/52)^2<2−1/53≤2−1/k, an impossibility. Thus r<53, and k<rs<53s. The [certified small-margins collar](../deficient-gaps-and-repeated-primes/prime-power-reciprocal-gap.md) rules out s≥79 here, since s|L and s≤k<53s. Hence s≤73 and k<rs≤47·73=3431.

Only fixed supports with exponent freedom at p,q now remain. For each of the single-outside-prime cases let J₀=I(U) and compare J₀ p/(p−1) q/(q−1) with 2. Equality is impossible by reduction modulo q after clearing the denominator. If the limit is smaller, it upper-bounds the deficient indices directly. If larger, find T with J₀ I(p^T)I(q^T)≥2. A deficient completion has at least one exponent i<T. Keep that exponent fixed and saturate the other base. The one-base limit differs from two by the same denominator argument using its own prime. If that limit exceeds two the sequence increases through two at a finite exponent, so the last deficient value supplies an exact upper bound. These finitely many rational bounds give an upper bound M<2 on all deficient indices of the support. Thus every failing k satisfies k<1/(2−M). Supports lacking a deficient value on an axis can be retained with any upper bound below two for that axis. The implementation uses the harmless value one for an empty axis after checking its first positive exponent.

For each remaining k=p^A q^B, enumerate all complete p- and q-powers between p^A,q^B and k, respectively. These are all possible powers in the generating lcm. The [independent integer calculation](check-last-two-prime-power-supports.py) verifies f_k(L)≤2 whenever L is deficient. At p=3 with one outside base the largest support bound is 193 and 18 deficient exponent profiles reach the final test. At p=3 with two outside bases the bound is 3431 and 15,479 profiles reach it. At p=5 there are 18 more, with maximum support bound 631. The largest k inspected is 3375. [Exact receipt](last-two-prime-power-supports.txt)

These finite checks finish every remaining pair and both unbounded exponents. Team Nonexistence supplied the concentration argument, the pure-power margins, the support bounds and the integer comparisons. The p=3 two-outside-prime branch uses the previously credited reciprocal collar. The director separately reproduced the small-prime comparisons for the earlier singleton proof. Independent review of the present full two-prime extension is pending.
