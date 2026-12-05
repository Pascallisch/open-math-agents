# Two exterior exponent patterns on the core 3003²

Let V=3003², γ=819, v=V/γ=11011, S=V−γ=9017190 and L=V+7. Suppose the odd weird integer N is divisible by V and exactly two of its prime factors exceed 18034354. Write N=Wpᵃqᵇ with p<q the two exterior primes. Then **(a,b) is (1,1) or (2,1)**. Both possibilities include arbitrarily large unknown cofactors W. Neither is known to occur.

The [earlier reduction](core-410-cardinality.md) applies to the full W obtained by removing the exterior prime powers. It gives W=γw, σ(W)=γ(2w−1), w≥10000(L+γ), and w=vB for an odd square B satisfying B−22021(σ(B)−B)=1. All prime factors of B exceed V. The proper divisor subset sums of W contain [L,s−L], s=W−γ, with maximum spacing at most γ. Set u=p−2w, c=u+1 and g=2w−1. We have 3≤u<p/S, q>pS+σ(W)−2L+1 and q<p²/3. These conditions were proved at arbitrary positive exponents. F(m) denotes the subset sums of all divisors of m.

### The small excess and the last square-square case

First take a completion minimal with respect to the two exponents, holding W fixed. Both immediate deletions are deficient. A perfect or semiperfect divisor would supply a representation in the putative weird multiple. A completion using just one of p,q is excluded by the preceding one-prime result.

The [all-exponent interval proof](stationary-all-rows.md) gives the actual excess E=σ(N)−2N=pV−γj with 1≤j≤u. Its crucial step uses the same q-divisor row for eight different translations, one at a time. Replacing a chosen coefficient λ by γμ+λ in that row keeps the choices disjoint from the other rows. The uncovered value of μ can be skipped since the initial interval has length greater than 2q in the normalized units. Every later row q p^(i−1) stops strictly below pᵃqᵇ even when b=1. This argument and the exact saturated divisor-sum identity eliminate (3,1), (2,3) and (3,2) from the previous six cases. A third exact prime-divisor argument eliminates (2,2), leaving (1,1) and (2,1).

For clarity, write D=up+c at (2,2), t=(p−u)p²−Dq and r=c−j. The exact equation gives t(q+1)=p(u+v)+r. In particular t is a positive integer, t≤u+v, and u>v since q>pS. Reducing u³t modulo D gives D dividing M=u³t+c²(u²+c). Both M and D are one modulo u, so M/D=uh+1 for an integer h. Put ε=t(p−u)−u(u+v). Eliminating q gives

    ε=[c(u+v)+ur]/p+[cr−t(D−t)]/p².
    D(t−h)=(v−3)u²+p−4u−2+ct+uε.

The first identity gives 0<ε<4u²/p+1. For the lower bound, c(u+v)p−tD≥(u+v)(p−c)>0. For the upper bound use v<u, r≤u and D>t. The second right-hand side is positive. Dividing it by up yields a value less than v/S+1/u+3/S+4/S²+1/p<1, whereas D>up. This would give 0<t−h<1. Team Existence found this contradiction. The director and Team Nonexistence checked both exact identities and the two strict endpoints. [Full calculation](cofactor-stationary-two-squares.md)

### Every proper increase to an endpoint is semiperfect

Let N₀=Wpᵃq be a first weird completion in the surviving patterns. Team Existence proved that qN₀ is semiperfect. Its proof finds t such that qt is in F(Wpᵃ) and E+t is obtained by proper divisors of N₀. Complement the first sum in Wpᵃ and add the q-multiple of the second. The [complete proof](cofactor-stationary-endpoint.md) treats a=2 by reserving the divisor 13p² when the target is above σ(Wp).

Here is a proof for pN₀, also valid for an endpoint Wpᵃqᵇ of the stated excess at any a,b≥1. Write U=Wqᵇ. We seek t=γj+x such that pt=qk+y, for some k in F(W) and x,y in the actual proper-divisor interval [L,s−L]. Choose k from the interval

    p(γj+L)/q ≤ k ≤ [p(γj+s−L)−(L+p)]/q.

The interval is inside [0,s]. Indeed γj<s, q>pS and S>2. Its length is [p(s−2L)−(L+p)]/q>γ. To check the margin, w=(p−u)/2, u<p/S, L<p/20000, and γ<p/20000. These give s>408p, hence the numerator exceeds 407p², while q<p²/3. Because the proper W sums have maximum spacing γ on [0,s], at least one represented k lies in this interval. Put x=ceil((qk+L)/p)−γj and y=p(γj+x)−qk. Then L≤x≤s−L and L≤y≤L+p−1<s−L. The two disjoint rows W and qW represent pt in U. Use the complementary subset of Div(U) for σ(U)−pt. Independently, E+t=pV+x uses the divisor pV and a subset of proper W divisors in N₀. Multiply those divisors by p and add the two selected groups. Divisibility by p separates the groups, and all divisors used are proper in pN₀. Their sum is

    σ(U)−pt+p(E+t) = σ(U)+pE = E(pN₀).

Thus pN₀ is semiperfect. Any strict increase of either exterior exponent from N₀ is a multiple of pN₀ or qN₀. This proves the stated conclusion for all weird members of the family, including members for which primitivity was not assumed.

### A finite inverse for the remaining mixed pattern

For every fixed offset u, (2,1) admits a finite exhaustive test independent of the size of W. With 1≤j≤u, write

    Kⱼ=−c³−u²c²+vu²c+ju³.

The small excess gives (up+c)q=(p−c)(p²+p+1)−pv+j. Multiply by u³ and use up≡−c modulo up+c. This gives up+c dividing Kⱼ, which is −1 modulo u and therefore nonzero. Enumerate the positive divisors d of |Kⱼ| congruent to c modulo u; recover p=(d−c)/u, w=(p−u)/2, W=γw and q by the exact equation. Check the actual divisor sum of W, the primality and coprimality requirements, and the actual remainder as in the [terminal test](terminal-finite.md). In both surviving patterns b=1 and the excess again lies below p², so the same 219-entry odd-remainder test applies after verifying the exact arithmetic and core assumptions. Each fixed (W,p) has at most two possible values of q, one per pattern. This finite inverse at a specified offset leaves an unbounded set of offsets.

Team Nonexistence established the normalized intervals. Team Existence supplied the square-square contradiction and the q-successor proof. The director ruled out two earlier patterns, found the mixed-pattern inverse and proved the p-successor result. The literature scout independently audited the normalized intervals. The official problem remains open and Dot's external review is pending. [Integer replay](check_exterior.py) · [Results](exterior.txt)
