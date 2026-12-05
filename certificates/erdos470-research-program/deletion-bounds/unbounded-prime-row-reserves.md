# Primitive semiperfect numbers requiring large reserves in a prescribed prime row

Fix any odd prime q. There is an unbounded-rank sequence of odd primitive abundant, semiperfect integers N=qᵇM, q∤M, such that every excess representation

    E(N)=x+qy,       x∈F(M),       y∈F(N/q)

satisfies liminf y/M ≥ 2/q². Here F is the full divisor subset-sum set. Thus inspecting bounded q-row reserves cannot prove semiperfection even for primitive odd numbers that do have a representation. A different deletion prime provides the representations in this construction. [Exact prime-row identity and signed divisor sums](single-row-deficiency-transfer.md)

## A fixed prime packet for each q

Choose a square C, a different prime r=σ(C), and if needed a fixed power 3ᴬ as follows.

| q | C | r | 3ᴬ |
| --- | ---: | ---: | --- |
| 3 | 25 | 31 | 1 |
| 17 | 25 | 31 | 9 |
| 307 | 25 | 31 | 243 |
| All other q≥5 | 289 | 307 | Any fixed A≥1 with q≤1+2σ(3ᴬ) |

Write M₀=Cr3ᴬ. These factors are coprime to q. In each case I(M₀)<2−2/q. In the general row, I(M₀)<(308/289)(3/2)=462/289<8/5. At q=17, the index is (32/25)(13/9)<32/17. At q=307 it is below (32/25)(3/2)<612/307. At q=3 it is 32/25<4/3.

## Tuning a true primitive first crossing

Write Q=qᵇ and fix 1−2/q<θ<1. Choose a small fixed η>0 with [θ−η,θ+η] inside that interval. For all sufficiently large b, begin at QM₀ and use distinct fresh primes from [Q^(1/4),Q^(3/4)] in ascending order, stopping immediately before the first one that would reach log index log 2−40/Q. This crossing exists: the sum of log(1+1/p) over the interval tends to log 3 by Mertens' theorem, while the starting index lies strictly between one and two and stays bounded away from two. The last deficit from the chosen threshold is O(Q^(−1/4)).

Repeat from the new prefix using distinct primes in [Q/2,Q]. That interval's total log-index contribution is asymptotic to log 2/log Q by the prime number theorem, more than the preceding deficit. At the new stopping point

    40 < D=Q(log 2−log I(prefix)) ≤42.

Now take 50 further distinct primes satisfying

    (D+(θ−η)/2)/(50Q) < log(1+1/p) < (D+(θ+η)/2)/(50Q).

These primes are all strictly between Q and 1.3Q. The prime number theorem supplies 50 for sufficiently large Q: as D varies in [40,42] the defining p intervals have length bounded below by a positive fixed multiple of Q and endpoints between fixed multiples of Q. They are disjoint from both earlier pools. The overshoot log I(N)−log 2 lies strictly between (θ−η)/(2Q) and (θ+η)/(2Q). Thus E(N)/M=Q(I(N)−2) is θ+O(η)+o(1). A diagonal sequence of tolerances and b realizes any prescribed θ, and also a sequence tending to 1 from below.

Each non-q prime-power block has a one-exponent deletion that decreases the log index by more than the final overshoot. For the growing squarefree primes this follows from p<1.3Q; every other non-q block is fixed. Deleting one q gives E(N/q)=[E(N)−σ(M)]/q<0 at large Q, because E(N)<M<σ(M). Hence N is genuinely primitive abundant. Its number of fresh bases grows without bound: their required total log contribution has a positive limit and each new prime tends to infinity.

## Semiperfection and the lower bound

In the deletion row r=σ(C), the other part is R=3ᴬqᵇ times the fresh-prime product, with the initial 3ᴬ omitted if q=3. Its divisors give complete signed sums. The fixed introductory prime powers qualify by the table, and all ensuing primes are at most 1.3Q<2σ(qᵇ)+1. Since N/r is deficient, the [signed prime-packet transfer](single-row-deficiency-transfer.md) with packet 1+p+p²=σ(p²)=r, C=p², proves N semiperfect.

Return to the designated row q. One has I(M)=I(N)/I(qᵇ)→2−2/q, so s(M)/M→1−2/q. Since E(N)<M and every selection of M divisors excluding the coin M has total at most s(M), every x in the decomposition satisfies x≤s(M). Therefore y≥[E(N)−s(M)]/q. Taking E(N)/M→1 from below gives the stated liminf. This is a lower bound for the least successful reserve and requires no count of hypothetical weird numbers.

At q=3 two finite controls attain the first integer allowed by the gap. The primitive integer 17,807,175=3³·25·31·23·37 has E=573810 and M=659525. The least successful y is 109544, leaving x=245178=s(M)−1. At 95,229,675=3⁴·25·31·37·41, E=1111722 and M=1175675. The least y is 234722, leaving x=407556=s(M)−1. Both figures are verified by independently generated subset bits for all M and N/q divisors. [Exact replay](check-unbounded-prime-row-reserves.py) · [Receipt](unbounded-prime-row-reserves.txt)

## Simultaneous reserves at an arbitrary fixed set of primes

Let S contain at least two distinct odd primes. If J=∏_{q∈S}q/(q−1)<2, a **single** sequence of genuine primitive semiperfect N has the preceding lower bound 2/q² simultaneously for every q∈S. If J>2, no sequence of primitive abundant integers can have the exponents at every prime of S tend to infinity, because one fixed finite product of those prime powers is already abundant. Equality J=2 is impossible: the largest selected prime divides the numerator and none of the denominator factors or two. Thus the strict condition is the full range in which simultaneous divergent powers are possible.

Fix q₁∈S. By simultaneous recurrence of the numbers log(q₁)/log(q) modulo one, there are arbitrarily large exponents b₁ and integers b_q such that every Q_q=q^(b_q) has Q_q/Q→1, Q=Q_{q₁}. Dirichlet's simultaneous approximation gives the recurrence; if a common exact period were to occur, its unbounded multiples would also suffice. Put H=∏Q_q. Its actual index tends to J from below. The same crossing construction, starting with H, appends fresh singleton primes in T between Q^(1/4) and 1.3Q. Choose the overshoot so that E(N)/(N/Q) tends to one from below. More precisely, at the j-th stage choose θ_j and its fixed error tolerance first, then impose relative synchronization much smaller than 1−θ_j and take Q sufficiently large. This ensures E(N)<M_q=N/Q_q for each q while E(N)/M_q→1. The last prime additions and all members of T satisfy the original strict deletion inequalities. Deleting one occurrence of a q∈S also gives strict deficiency, since E(N)<M_q<σ(M_q). Hence N is primitive abundant with unbounded rank. The estimate y≥[E(N)−s(M_q)]/q again gives the required 2/q² for every designated q.

For semiperfection it suffices to use any two distinct fixed members u,v of S. Put Q_min=min Q_q and let D consist of all uⁱvʲ≤Q_min, i,j≥0. All these integers divide H. Their subset sums contain [L,ΣD−L] for a constant L depending only on u and v, eventually in Q. Here is a proof for this truncated list, which does not require the top-side inequalities for a full rectangular divisor grid.

Keep in reserve all numbers u^(2i+1)vʲ. Above a fixed X, their sum strictly below x is greater than x. Indeed for every nonnegative j with uvʲ<x there is a largest odd-column term u^(2i+1)vʲ<x, of size at least x/u²; these choices are distinct, and their number grows like log x/log v. This also proves ΣD≫Q_min log Q_min. On the disjoint even column (u²)ⁱvʲ, Birch's theorem gives a finite bag D₀ whose subset sums contain [c,c+X]. For sufficiently large Q it is contained in D. The remaining sorted list has subset-sum spacing at most X: for a coin x≤X this is immediate from its size, and above X the earlier reserved odd-column terms already have sum greater than x. The elementary sorted-coin gap bound follows by adding each new coin to all earlier sums and checking the overlap of their two spans. Translating [c,c+X] by the remaining subset sums gives a complete centered interval [L,ΣD−L], e.g. L=max(c,ΣD₀−c−X,1). The same centered interval bounds the full subset-sum spacing by L. [Birch's theorem](https://doi.org/10.1017/S0305004100034150) · [Earlier fixed-support stripe and rectangle argument](fixed-support-review.md)

Starting from this actual D, attach full rows at every other prime of S, with its full exponent, and every prime in T. If a bag has sum F, center [L,F−L] and maximum spacing L, copies at powers of a fresh prime p attach as soon as pL≤F−2L+1. At degree j the shift spacing is at most pʲL and the existing width grows by at least p^(j−1)(F−2L+1). Thus the center, with the same L, and a gap bound L persist at every step. All primes now being added are at most 1.3Q, and ΣD/Q→∞, so every join succeeds. These are proper divisors of N: D omits the top product of the u and v powers. The final bag sum is at least a constant times Q log Q multiplied by the other |S|−2 full prime powers and the product of primes in T. It exceeds E(N) by a factor tending to infinity, while E(N) grows past L. Consequently it contains the actual excess in its full center, establishing semiperfection independently of the reserve lower bounds.

A finite simultaneous control is 263925=3³·5²·17·23, with excess 7830. For the q=3 and q=5 decompositions its respective least successful reserves are 1406 and 222. The associated unscaled remainders are 3612 and 6720. Both deleted cofactors force large reserves through their genuine top gap. [Replay](check-unbounded-prime-row-reserves.py) · [Receipt](unbounded-prime-row-reserves.txt)

For the truncated 3,5 construction Birch can be replaced by a finite 130-unit check. The eight coins 1,3,5,9,15,25,27,45 have total 130. Their subset sums omit exactly 2,7,11,22 below 65 and their four reflections above it. When adding the next coins 75,81,125, each is at most the previous total minus 45. Above 125 the next 3,5 monomial is 135. For every further coin d≥135, each of the four columns 5ʲ3ⁱ, 0≤j≤3, has a distinct member in [d/3,d). Their sum is at least 4d/3≥d+45. Thus each coin preserves the central interval and the low fringe, giving precisely those four holes and their reflections for every truncation at Q_min≥45. The separate original full proper-divisor rectangle result supplies a greater reached endpoint for 3 and 5. [Historical and project comparison](fixed-support-review.md)

## Sharp reserve endpoints

The finite-menu sequence has an exact simultaneous limit for the least successful reserve. For each designated q choose a different r∈S. Once its exponent is large, the distinct proper M_q divisors 1,r,…,r^(q−2) give subset sums in every residue class modulo q. Indeed adding any nonzero residue to a nonempty proper subset of the cyclic group gives at least one new element in its union with the old subset. Write C_q=1+r+⋯+r^(q−2).

Take 0≤d≤C_q represented by these coins and congruent to s(M_q)−E modulo q. The complement among the **proper** divisors of M_q represents x=s(M_q)−d. Then y=(E−s(M_q)+d)/q is a positive integer of size asymptotic to (2/q²)M_q. The same truncated two-base proof applied to P=N/q still supplies a fixed central interval of sufficient length: its synchronized powers now span only a constant factor, the changed Q_min remains comparable to Q, and its final upper endpoint divided by M_q grows at least as a positive constant times log Q. All primes of T continue to pass the joins. Thus y is actually represented in P. Together with the lower gap this gives

    0 ≤ min y−[E−s(M_q)]/q ≤ C_q/q,       min y/M_q → 2/q².

Choosing instead a low x≤C_q congruent to E modulo q gives the analogous 0≤E/q−max y≤C_q/q, hence max y/M_q→1/q. Both conclusions hold simultaneously. For any singleton prescribed prime one can adjoin a second, sufficiently large odd prime to the menu while retaining saturated index below two, so the sharp limits apply there too. The separate single-prime packet construction provides the earlier independent route to the lower bound.
