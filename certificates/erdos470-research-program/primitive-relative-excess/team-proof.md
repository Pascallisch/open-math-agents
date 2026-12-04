# A global upper bound on the excess of a primitive odd weird integer

For every primitive odd weird integer N, writing E=σ(N)−2N, one has

    E ≪ N (loglog N / log N)².

The implied constant and asymptotic threshold are absolute. There is no assumption on prime rank or spread, minimum prime, exponent, or gcd(E,N). If every positive input exponent is at least b, for a fixed b≥1, the exponent two in the display can be replaced by 2b with a b-dependent constant. In particular an odd excess forces N square and yields the fourth power. These statements leave bounded excess open.

Put X=max p^a over exact prime-power factors. Every proper divisor of a primitive weird N is deficient: an abundant proper divisor must either be semiperfect (which makes N semiperfect) or itself weird (contrary to primitivity), while any perfect divisor is itself semiperfect. The same conclusion holds at a least odd weird N. Thus deleting one p gives I(N)<2(1+1/(p+⋯+p^a)), and E<2N/X. Cohen's 1983 Theorem 1(ii) is this primitive-abundance inequality; his Theorem 7 gives the older one-logarithm upper bound at arbitrary primitive abundant integers. [Cohen, pp. 124–125 and 131–132](https://doi.org/10.1017/S1446788700019819)

Take the dyadic half-open shells [Y,2Y), Y=2^j, with prime bases counted just once in their unique shells. Suppose some Y≥(log X)^3 has at least c₀√Y input prime bases for the absolute constant in the [previous divisor-shell theorem](dense-shell-literature.md). The unitary factor H on those bases includes their *full* prime powers. That theorem gives [g,s(H)−g] in the proper divisor subset sums for g≤c₁Y^(5/2), using Szemerédi–Vu to first construct an arithmetic progression from a quarter of the primes. The interval is obtained after filling residues, reserving another prime to scale the middle interval, and adding all remaining proper divisors by their predecessor masses. [Szemerédi–Vu, Theorem 1.1](https://annals.math.princeton.edu/2006/163-1/p01)

We have H≥Y^(c₀√Y), s(H)≥H/(2Y). Since log X≤Y^(1/3), for all sufficiently large X this exceeds g(X+2). Moreover H≥g. If A=N/H>1 then A is a proper deficient divisor, and every prime dividing A is ≤X. Thus the [arbitrary coprime cofactor folding lemma](dense-dyadic-divisors.md) gives [g,s(H)σ(A)−g] from proper N coins, with E≤s(H)σ(A)−g by deficiency of A. If A=1 use the original proper H interval and s(H)−E=N≥g. Weirdness therefore forces E<g. This step includes Claude Duet's earlier maximum-gap and deficient-complement method and its unrestricted coprime-cofactor extension.

In this dense case E≪X^(5/2), hence also E≪N^(5/7) by combining with 2N/X. More sharply, as the director observed, log N≥c₀√Y log Y implies Y^(5/2)≪(log N/loglog N)^5, using the increasing inverse of t log t. The latter bound with its absolute constant needs no estimate on X or any rank cap.

If no such shell exists, all primes in the low shells below (log X)^3 contribute O((log X)^3) bases since their union lies below 2(log X)^3. All other shells through X contribute at most c₀Σ_{2^j≤X}2^(j/2)≪√X, by the convergent reversed geometric series. This accounts also for primes in the final partially occupied shell. Thus ω(N)≪√X and log N≤ω(N)log X≪√X log X. If X≥(log N)² the primitive bound immediately suffices. Otherwise log X≤2loglog N and X≫(log N/loglog N)². This proves the global assertion. Bounded X gives only finitely many input integers and is absorbed into the absolute constant.

If every exponent is at least b then every base is ≤X^(1/b). In the same sparse alternative ω≪(log X)^3+X^(1/(2b))≪_b X^(1/(2b)), giving the exponent 2b by the same split at X=(log N)^(2b). The dense alternative is unaffected. The literature scout observed this extension and verified the primary input and Cohen comparison.

For a separately effective elementary alternative use the [explicit 100Y^(3/4) divisor shell](dense-dyadic-divisors.md). In its sparse case ω≪X^(3/4), giving E≪N(loglog N/log N)^(4/3), with no additive-combinatorics theorem. Alternatively the explicit Bringmann–Wellnitz version in the first shell note gives ω≪sqrt(X log X), hence E≪N(loglog N)^3/(log N)^2, with all constants in the shell available arithmetically.
