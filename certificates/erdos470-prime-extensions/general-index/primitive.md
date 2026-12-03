# A size cutoff independent of excess for a minimal odd witness

Let N>1 be odd and nondeficient, so σ(N)≥2N. Assume every proper divisor is deficient. Write k for the number of distinct prime factors and L=∏min(e+1,4), over the exact prime powers pᵉ∥N. Then

    N ≤ (5k)^(L−1).

Consequently, **if any odd weird number has at most k distinct prime divisors, one exists below or at (5k)^(4ᵏ−1)**. This cutoff requires no bound on the abundance excess or the prime exponents. At k=7 the general cutoff has 25,297 decimal digits. For a squarefree witness at the same rank, L=128 and the cutoff has 197 digits.

Dickson proved in 1913 that there are finitely many odd perfect and primitive abundant numbers at each fixed number of distinct primes. The argument here gives a direct, exponent-sensitive numerical cutoff for that finiteness statement. We make no claim of optimality. [Dickson, *Finiteness of the odd perfect and primitive abundant numbers with n distinct prime factors*](https://doi.org/10.2307/2370405)

## Removing one prime

Set I(N)=σ(N)/N and δ=I(N)−2. For each exact prime power pᵉ∥N set H=pσ(p^(e−1)). Since σ(pᵉ)=pσ(p^(e−1))+1, multiplicativity gives

    I(N) = I(N/p) (1+1/H),       pᵉ ≤ H.

The strict deficiency of N/p gives δH<2. This remains valid if N is perfect.

## The ordered events cannot stop early

Use the ordered product approximation from the relative excess proof, changing the value of the second event for a large exponent. For e≤3 put a single event at p that installs the exact index σ(pᵉ)/pᵉ. For e≥4 put the event that installs p/(p−1) at p and the event that replaces it with the exact index at **pᵉ**. The correction at the latter event multiplies the current value by 1−1/p^(e+1). If z is the smallest unprocessed event, every still outstanding correction is at least 1−1/z. Likewise every unstarted prime contributes an index at most (1−1/z)⁻¹. [Product approximation and integer gap inequalities](README.md)

Let U/D be the displayed mixed product, retaining the unreduced denominator, and let C=5k. While an event remains, U≠2D. When a limiting prime is present, the largest such odd prime divides U and does not divide 2D. Without a limiting prime, U/D is the index of a proper unitary divisor and is strictly below two. Now suppose the next event satisfied z>CD. The gap inequalities give |I(N)−2|≥1/(2D). Since N is nondeficient, δ≥1/(2D).

Let pᵉ be the exact prime power to which the next event belongs. In both event types z≤pᵉ≤H. But δH<2 and δ≥1/(2D) force H<4D. This contradicts z>5kD. Thus every event satisfies z≤CD when it is processed.

Assign weight e+1 to a direct event and weight 2 to each of the two events for e≥4. For an event at z with weight a+1, the next denominator satisfies D′≤Dzᵃ. At the second event specifically, D is multiplied by pᵉ/(p−1)≤z. As z≤CD, we have CD′≤(CD)^(a+1). Starting at D=1, after all events this gives CN≤Cᴸ, which proves the bound.

## Passing to a weird divisor

Among the weird divisors of an odd weird integer choose one minimal under divisibility. If a proper divisor of it were perfect or semiperfect, multiplying the divisor representation by the quotient would give a representation of the chosen integer. A proper abundant divisor without such a representation would itself be weird, violating minimality. Hence all proper divisors of the chosen integer are deficient. It has at most k distinct prime factors, and L≤4ᵏ. This proves the asserted cutoff at fixed k. The existence question still ranges over every k.

A second argument keeps the original event at p^(e+1). On any early stop the same deletion inequality forces pᵉ<4D for every prime factor. Every base must already have started, since an unstarted prime would be at least z>5kD. If w large exponents still have their limiting index, replacing their denominators to finish multiplies D by at most (2D)ʷ, since p−1≥2. Writing W for the product of processed weights, we have CD≤Cᵂ and W·2ʷ=L. Hence CN≤(CD)^(w+1)≤Cᴸ by w+1≤2ʷ. If there is no early stop the original denominator induction already gives the result.

The arithmetic in the deletion and cutoff steps is checked in Lean. Two Python checks use the different event orderings above and generate their inputs independently. [Lean arithmetic](PrimitiveBound.lean) · [Verification output and example cutoffs](primitive-results.txt)

    python -BI primitive_sieve.py
    python -BI primitive_factors.py
    lean -DwarningAsError=true PrimitiveBound.lean

Codex derived and checked this bound for Pascal Wallisch.
