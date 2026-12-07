# An asymmetric actual-core CRT bridge

Nonexistence II, 7 December 2026. This is a structural continuation of Thing 2's signed T14 counterexample and the physical local-window work in `t14-local-window-actual-core.md`. It uses the true core divisor sum and deficiency, and makes no complete-unit-row assumption. The finite-interval and residue-overlap principles are related to earlier project work and Thing 2's T14 bridge; no historical novelty is asserted for those elementary ingredients.

Let N=Kpqr, with K deficient and unitary to three distinct fresh singleton primes p,q,r. Put S=σ(K), d=2K−S>0, E=σ(N)−2N>0, and A=U(K), the subset sums of the distinct full divisors of K. Set A₀=S(1+p+q). For any a,b,c∈A the physical expression

    A₀−c−pa+pq b                                            (1)

is a sum of distinct proper divisors: the unit row omits the c-subset, the p-row omits the a-subset, the q-row is full, and the separate pq-row takes the b-subset. Reuse of the same core divisor in different rows is allowed because the physical divisors differ. Thus (1)=E gives an actual hit.

The true deficiency places the target exactly:

    E−A₀=S(r+pq+pr+qr)−d pqr.                              (2)

Let

    c₀≡A₀−E≡−S(q+1)r (mod p).                              (3)

Suppose A contains integer intervals [a₀,a₁] and [b₀,b₁] with a₁−a₀≥q−1. If A contains any c satisfying c≡c₀ (mod p) and

    A₀−E+p(qb₀−a₁) ≤ c ≤ A₀−E+p(qb₁−a₀),                 (4)

then the actual excess E is represented. Bounds (4) may be intersected with [0,S] before testing A. Indeed Z=(E−A₀+c)/p is an integer in [qb₀−a₁,qb₁−a₀]. For each integer b in [b₀,b₁], the possible qb−a, a∈[a₀,a₁], form an interval; successive intervals touch by the width hypothesis. Hence Z=qb−a for actual a,b∈A, and (1) gives the witness. All bounds are literal integer inequalities.

The same actual intervals may be used for a and b, since their p and pq rows are disjoint. Different intervals can be chosen to improve placement. If one is given an actual subinterval of [0,S] contained in A of at least p consecutive integers *inside* (4), it supplies c₀ automatically; otherwise the residue needs an actual local subset-sum check. A gcd or hull condition alone does not supply it. A least weird miss must fail this test for every choice of ordered p,q,r and every eligible pair of raw intervals, so the forbidden residue windows are simultaneous constraints on one core subset-sum set A. Their intersection is not asserted empty here.

## The no-supplier distinction and T14

If gcd(pqr,E)=1, then each exterior prime is coprime to σ(N). In particular p∤S(q+1)r, so c₀ in (3) is nonzero. Every witness of the restricted form (1) must therefore omit a nonempty unit-row subset. The T14 shortcut c=0 cannot carry over directly to this no-supplier branch; this is a structural consequence, not a counterexample to the more general bridge.

For the signed T14 input K=171, p=5, q=11, r=113, S=260, d=82 and E=8550, one has gcd(pqr,E)>1 and c₀=0. The actual values c=0, a=10 and b=76 give

    E=260(1+5+11)−5·10+55·76.

Here a=1+9 and b=19+57 are actual core subsets. This is the 18-divisor asymmetric witness in `t14-local-window-actual-core.md`; it does not satisfy the interval-width premise a₁−a₀≥q−1, since the longest raw core runs have only two entries. It demonstrates a local physical hit beyond that sufficient criterion, not a solution to Thing 2's paired-row model. The signed T14 counterexample and its 171 chosen scale remain unchanged.

Oddness is not used in (1)–(4). For the even weird number 70 no physical selection satisfying these hypotheses can hit its actual excess. The remaining obstacle is to prove an interval and a forced residue-window intersection from the actual deficient core and all other simultaneous misses; no such general implication or odd weird candidate is claimed.
