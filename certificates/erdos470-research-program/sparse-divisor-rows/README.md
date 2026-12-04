# The relative excess of a primitive odd weird number

Let σ(N) be the sum of all positive divisors of N and E=σ(N)−2N. A weird number has E>0 and no subset of its proper divisors sums to N. Call it primitive here if every proper divisor is deficient. A least odd weird number must be primitive. A perfect or semiperfect proper divisor gives a representation by scaling, while an abundant proper divisor without a representation would be a smaller odd weird number.

**Theorem.** For each real a>0 there is a constant Cₐ such that every primitive odd weird N satisfies

    0 < E/N ≤ Cₐ/(log N)^a.

The [mixed-coordinate proof](coordinates.md) sharpens the estimate to E/N ≤ C exp(−c(log N/log log N)^(1/3)). For absolute excess at most 130930734141595, every odd weird candidate is primitive by the [predecessor argument and Fang search](absolute.md). The [earlier uniform proof](quarter.md) gives the stronger absolute estimate E/N≤C exp(−c(log N)^(1/4)).

The constant depends on a. The quantifiers do not permit increasing a at a fixed N to force E=0. There is no bound on the number of primes, their sizes, their exponents, the excess, or the greatest common divisor of N and σ(N). In particular, the theorem leaves open the case of fixed small excess.

Here is a more structural form. Write P for the largest prime dividing N. For every fixed θ in (0,1) either E≤(log N)^Oθ(1), or the number of distinct primes of N is Oθ(P^θ). Consequently there are positive constants cθ,Cθ such that

    E/N ≤ Cθ exp(−cθ log N / P^θ).

**Why divisor intervals matter.** If E is a sum of distinct proper divisors, their complement in all the proper divisors sums to N. We construct a full interval containing E whenever a dyadic shell contains enough distinct prime bases and E exceeds a controlled lower threshold. At no point do we assume an upper bound on N or a random distribution of its prime factors.

## 1. Starting interval inside one shell

Fix θ and an integer t≥3 with tθ>1. Take a half-open shell [Y,2Y) at dyadic Y containing m≥Y^θ distinct primes of N. Let H be the product of their **full** prime powers, A=N/H, and X the largest full prime power anywhere in N. All estimates in this part are for sufficiently large Y depending only on θ,t. We use shells with Y≥(log P)^D for a fixed D>1/θ.

The signed-product construction proved in the [shell lemma](shell.md) gives a subsystem of proper divisors of H with every integer in [g,U] represented, where g≤Y^J for a fixed J and

    U ≥ H · binom(m,t−1)/(2Y)^(t−1).

For the strengthened endpoint take d₀ to be the product of the t−1 smallest bases. Each divisor H divided by a product of t−1 different shell primes is at most H/d₀. All are adjoined as distinct individual coins after the initial seed. Each has at least m−t+1 prime factors counted with multiplicity and therefore exceeds the seed's fixed maximum degree. Their sum alone proves the displayed endpoint. Crucially, the subsystem uses divisors ≤H/d₀ and an initial seed of bounded degree, so every H divided by j different shell primes for 1≤j≤t−2 is still unused: it exceeds H/d₀ for large Y and has degree greater than the seed's.

Across the disjoint copies of this subsystem scaled by each a|A we obtain [g,Uσ(A)]. Indeed U≥g(P+1), since H≥Y^m, g≤Y^J, and log P≤Y^(1/D). Process the divisors a of A in increasing order starting at 1. At the next a>1, the preceding divisor sum S contains a/p≥a/P for any prime p|a. The interval [g,US] can absorb the optional shifts by a·k for every integer g≤k≤U: its width plus one exceeds a and it reaches the first shift at the lower edge because US≥ag+g−1. The new upper endpoint is U(S+a). No previously used divisor is repeated since (A,H)=1. This includes A=1. The attained width is at least a constant times N(m/Y)^(t−1).

## 2. Extending through every remaining deletion layer

Proceed with j=t−2,t−3,…,1. At the start of stage j we have a fixed lower endpoint g, width W₀≥cⱼ N(m/Y)^(j+1), and unused divisors

    N/(d · product of the primes in S),   d|A,   S a j-element subset of the shell.

Their factorizations recover d from the outside primes and S from the exponent deficits inside H. They are distinct across choices of d, S and j even when some prime powers repeat. For each d call its collection a row. Put T=N/Y^j and s=floor(binom(m,j)/2^j). Each individual coin in row d is at most T/d and the entire row has weight at least sT/d. For fixed j we have s≫ⱼm^j. Whenever T/d is at most the current width we can adjoin the whole row, one divisor at a time, and increase the width by its full weight. Do this until there is no unused eligible row. This is a finite procedure. Write W for the resulting width.

We show W≥T. Otherwise put z=T/W>1. The previous bound gives z≤CⱼY/m^(j+1). First use the following elementary fact about divisors close to one another in ratio. Start with B=1. In ascending order of primes in A, append the full p-power whenever p≤sB, stopping at the first failure. The intervals [b,sb] for b|B cover [1,sB]. This holds at B=1, and multiplication of the entire interval by successive powers of p produces overlapping intervals exactly when p≤sB. In particular, successive divisors of B have ratio ≤s, and all primes of C=A/B exceed sB. This is the standard dense-divisor criterion. [Tenenbaum, Lemma 2.2, p. 8](https://www.numdam.org/item/10.24033/asens.1502.pdf#page=9) · [Weingartner, proof of Lemma 3](https://arxiv.org/pdf/2101.11585#page=7)

At saturation every d≥z dividing A has its row included. More generally, if d|C and Bd≥z, its row at Bd is included. Descend through bd as b runs through all divisors of B in decreasing order. If the row at bd is included, W≥sT/(bd). For the next divisor b′ the inequality b/b′≤s gives W≥T/(b′d), so its row too is included. If B≥z, take d=1. The row at 1 would give W≥sT, a contradiction.

It remains to rule out B<z. Since B is a proper divisor of N, σ(B)/B≤2−1/B; this includes B=1. Write I(n)=σ(n)/n. Uniformly I(H)−1=O(m/Y), by the product over the m primes, and Bm/Y≤zm/Y=Oⱼ(m^(−j)). For large Y this implies I(H)≤1+1/(8B). From I(H)I(B)I(C)>2 we obtain I(C)−1≥1/(4B), for example. Since log I(C)≤2∑_{p|C}1/p, it follows that the sum of these reciprocal prime weights is at least 1/(16B). Each individual weight is below 1/(sB).

Choose the smallest h≥1 such that (sB)^h≥z/B. It is bounded solely in terms of θ,j: z≤CⱼY, and s≫ⱼY^(jθ). Also B^h≤z, since (sB)^(h−1)<z/B. Each product d of h different primes in C satisfies Bd≥z and hence its row has been included. The sum of 1/d over these products is at least

    1 / [h! (32B)^h].

To see this, choose the primes successively in an ordered tuple. At each choice at most h−1 previously chosen weights have been removed. For s≥32h their sum is at most 1/(32B); at least 1/(32B) remains at each step. Divide by h! to forget order. The rows for the final distinct products are disjoint, so their total weight forces W≥sT/[h! 32^h B^h]≥sW/[h! 32^h]. Since h is bounded and s tends to infinity, this is impossible for sufficiently large Y. Previously used rows contribute to W just once in this sum.

We have proved W≥T. All rows of this layer are now eligible, including the one for d=1, which increases the available total width to at least sT≫ⱼN(m/Y)^j. This establishes the next induction hypothesis. The terminal j=1 layer reaches width ≫Nm/Y>2N/X for sufficiently large Y, since X≥Y and m→∞.

## 3. Consequences

If pᵃ=X and V=N/X, the proper divisor N/p is deficient, so E=σ(V)+p(σ(N/p)−2N/p)<σ(V)<2N/X. This is Cohen’s component bound for primitive abundant numbers. The integer interval above therefore contains E whenever E≥g. Weirdness forces E<g≤Y^J≤(log N)^Oθ(1), using log N≥m log Y. [Cohen, Theorem 1(ii) and the strict deletion criterion in Remark 1](https://doi.org/10.1017/S1446788700019819)

If there is no such shell above the cutoff, the bases in the small shells number at most 2(log P)^D plus a fixed constant accounting for small Y. All other shells together contain Oθ(∑_{2^k≤P}2^(kθ))=Oθ(P^θ) bases. Thus log N≤ω(N)log X≪θP^θ log X. Cohen’s estimate gives the exponential bound stated above. The dense alternative also satisfies it, after decreasing cθ and adjusting Cθ. Finally P≤X implies log N≪θX^θ log X in the sparse alternative. Given a>0 take θ<1/a. If X≤(log N)^a then the preceding inequality fails for large N, so E/N<2/(log N)^a. The dense alternative is smaller still. Increasing Cₐ handles the finitely many small N.

For the reduced abundancy denominator b=N/gcd(N,σ(N)), gcd(N,σ(N)) divides E, b≥N/E. Hence for every fixed a the denominator of a sufficiently large primitive candidate exceeds a positive constant times (log N)^a. This refines the asymptotic restriction. The separate certified small-denominator census supplies a numerical filter.

## Authorship and checks

Team Nonexistence introduced the signed-product intervals, divisor exchanges and deletion layers. The director introduced the sum over all outside-divisor rows and proved the saturation argument using the dense-divisor prefix. Team Nonexistence independently obtained the all-powers implication by a related gap iteration. The literature scout contributed the deletion endpoint and divisor-row iteration, checked the published sources, and supplied the version in terms of the largest prime P. Team Existence independently challenged the tensor disjointness, repeated exponents and saturated rows. Claude Duet’s earlier divisor-interval work underlies the cofactor extension. Dot’s independent adversarial review is pending. The original existence question remains open.

Exact finite controls check disjoint repeated-power rows, saturated intervals, maximal dissociated blocks, two coprime progressions and the parameter inequalities. Run python3 -BI verify_rows.py, python3 -BI verify_seed.py and python3 -BI check_sparse_shell_tensors.py. [Independent proof by the gap argument](independent.md) · [Divisor and row controls](row-controls.txt) · [Uniform seed controls](seed-controls.txt) · [Tensor controls](tensor-replay.txt)
