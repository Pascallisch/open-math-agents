# Actual-excess successor gcd and paired physical rows

Terra Nonexistence I, 7 December 2026. This is an arbitrary-rank, arbitrary-excess necessary condition for odd weird integers, combining a direct divisor-sum congruence with the physical prime-row setup in `first-abundance/actual-excess-ii/first-pass.md`. The use of paired rows is related to earlier physical row and packet arguments; no literature-wide novelty claim is made. It does not prove nonexistence. Independent review pending.

Let N be any odd abundant integer, E=σ(N)−2N its actual positive excess, and p^a||N with a odd. Put h=N/p^a and u=(p+1)/2. Since p+1 divides σ(p^a), it divides σ(N), so reducing the actual equation modulo p+1 gives the exact identity

    gcd(p+1,E)=gcd(p+1,2N)=2 gcd(u,h).                 (1)

The last equality uses gcd(u,p)=1 and gcd(2u,2N)=2gcd(u,N). In particular E is even, gcd(p+1,E) has exactly one factor 2, and gcd(u,h) divides gcd(N,E). Across *all* odd-height blocks, the lcm of these gcd(u,h) factors divides gcd(N,E); they need not be coprime and their product cannot be used without further proof. Thus gcd(N,E)=1 forces gcd(p+1,E)=2 for every odd-height block, at any rank and height. This is an arithmetic condition, not a subset-sum contradiction.

If p+1|E, then (1) implies u|h and u|gcd(N,E). Since h is odd, u is odd, so p≡1 mod4. Set F=E/(p+1). For each 0≤j≤(a−1)/2 and divisor d|h, the pair

    p^(2j)d,  p^(2j+1)d

consists of distinct divisors of N and sums to (p+1)p^(2j)d. The pairs at distinct (j,d) are disjoint. At the last level j=(a−1)/2 omit d=h, because the second member would be N itself; all remaining members are proper. Therefore if the multiset of coefficients p^(2j)d, with precisely that final omission, has a subset summing to F, the same actual E is a sum of distinct proper divisors, and N is semiperfect. Equivalently, for odd weird N with p+1|E, **every** odd-height block must simultaneously satisfy both u|gcd(N,E) and this literal coefficient subset-sum miss. The multiset may contain equal numerical coefficients only if the corresponding physical pairs differ; distinct p-adic valuations and gcd(p,h)=1 actually make the listed coefficients distinct here.

## Physical controls and limitations

For N=3465=3²·5·7·11, σ(N)=7488 and actual E=558. The p=5 block has u=3, gcd(6,558)=6=2gcd(3,693), and F=93=63+21+9 with all three coefficients proper divisors of h=693. The six disjoint proper divisors 63,315,21,105,9,45 sum to 558. Thus the arithmetic gcd condition can hold while the paired subset hit makes N semiperfect; it does not imply weirdness.

For N=1575=3²·5²·7, σ(N)=3224 and E=74. The only odd-height base is 7 and 8∤74, although E=5+9+15+45 is represented. Thus the p+1|E premise is not automatic and the paired test is not a necessary route to every semiperfect representation. At even weird N=70 with E=4, the oddness premise of (1) is unavailable for its 2-block; no parity-free conclusion from the odd-block statement is asserted.

The elementary gcd identity also applies to nonprimitive odd abundant numbers; odd weirdness is used only to force the subset miss. These conditions leave cases with p+1∤E for every odd-height block, overlap of the required gcd factors, and arbitrary even heights entirely open. They do not give a fixed-E or fixed-rank exclusion and do not solve Erdős 470(i).
