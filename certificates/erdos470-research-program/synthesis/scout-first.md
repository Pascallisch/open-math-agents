# First independent cross-team synthesis

Scope: internal scout synthesis; current as of this local read. Sources: public research results and reviewer receipt summaries in `../REFEREE.md`, `../DIRECTOR.md`, `../ninetyfourth/result.md`, `../ninetyfifth/result.md`, both team ledgers and `../literature/fixed-rank-deficient-priority.md`. The public commit identifiers in REFEREE record director-verified publication, not external referee acceptance. This synthesis is neither a blind-round report nor a referee verdict.

## A cross-team implication: finite inverse family outside the CF band

Fix r. There are effectively finitely many odd N=ypq satisfying all of: y>1 is deficient-perfect, g=2y−σ(y) is a positive divisor of y, ω(y)≤r, p and q are distinct odd primes fresh to y, and σ(N)−2N=2g. No strict primitivity, squarefreeness of y, lower bound for either prime, or continued-fraction approximation band is assumed.

Proof: the odd one-omission height theorem in `ninetyfourth/result.md` effectively bounds y in terms of r. For each y, let v=y/g>1. Multiplicativity gives the two-prime factorization from `ninetyfifth/result.md`:

    (p−2v+1)(q−2v+1) = (2v+1)(2v−2).

The right side is positive. The two factors cannot both be negative: with p,q≥3 their absolute values are at most 2v−4, whose square is strictly below the right side. Thus they are positive integer divisors of a fixed integer. Enumerate divisor pairs and test primality and freshness. This uses the t=1 theorem and the existence team's inverse equation in combination; the individual ingredients are already recorded, so no novelty claim is made for this corollary. Its relevance is a finite, all-excess inverse family outside the large-q terminal restriction, not a finite-rank theorem for arbitrary odd weird numbers. The known y=3003² gives an actual completion (22051,16186903), excess 1638, and is semiperfect, so the family and the necessity of an additive test are both real.

## Why nearby advances do not combine into a solution

* In the large-terminal theorem, repeated q is excluded at q≥αv², but the b=1 exception has **two** branches: deficient-perfect y, or deficient-perfect H=yp^a with p≡1 mod4 and 4|a. The seven-base inference via the four-base classification applies to the former branch, not automatically the latter. The complementary q<αv² range remains unbounded. See `ninetyfifth/result.md`.
* Fixed t and bounded ω give finiteness only for odd deficient numbers whose deficiency is a sum of t divisors. An odd weird number is abundant; its excess is specifically *not* such a sum. The result controls the special deficient cofactors above, not 470(i) in general. Also, its odd-t parity argument does not cover even t.
* Modulus-by-modulus controls built by Team Existence are strictly primitive and semiperfect; their actual excess is greater than the prescribed small target. They refute any method relying solely on the recorded finite congruence/character data and shape, not a possible exact-excess argument. See `existence/coprime-three-five-p7-e42-all-moduli.md`, `.../coprime-three-five-43-quartic-control.md` and REFEREE's 04:53 entry.
* The 3,5-free singleton-283 sieve produces a huge **necessary** rank/size lower bound, not global exclusion. E42 rank-201/202 exclusion is likewise restricted to 7h², squarefree h, coprime-to-105 and its stated exact excess. The general fixed-rank finiteness theorem does not impose a rank bound on these abundant candidates.

## Highest-value missing general lemmas

1. A proper-divisor subset-sum theorem for a deficient-perfect y with g=2y−σ(y): characterize when 2g is representable, or when 6g is representable in the square-block exception. A blanket 2g-representation theorem would exclude the E=2g inverse family, but is unproved and must be tested against legitimate deficient-perfect or almost-perfect cofactors; g=1 is a conditional obstruction to such a blanket claim. The two-old-divisor criterion and the 3003² control are in `existence/square-gap-two-prime-additive.md`. Existing 5|y/g suffices for 6g, not generally for 2g.
2. A mechanism covering arbitrary q<αv², including unbounded rank and arbitrary prime exponents, or a general structural exclusion for the H-branch. Merely strengthening a bounded-window or restricted-exponent test does not cover this complement.
3. For the construction route, an actual deficient-perfect seed satisfying the fresh-prime and subset-sum tests, or an effective global obstruction to all such seeds. Local congruence solubility and semiperfect numerical controls do not realize a weird candidate.

## Publishability and priority, provisionally

* **Fixed odd omissions with explicit height bound:** a compact independent theorem with broader hypotheses than distinct proper omissions and an explicit algorithmic estimate. Potentially publishable as an elementary effective finiteness result after checking the recurrence and searching for earlier quantitative/general-omission work. Qualitative t=1 priority cannot be claimed: [Adajar's 2019 author abstract](https://data.taipei/api/dataset/e14e1cb9-8de3-453a-b02b-ddbe5eac4052/resource/7cbd08dc-706b-4d4e-b44c-8bfc525ce987/download#page=11) explicitly states it, and his 2016 thesis is identified, though its proof has not been located. [Dutta–Saikia Conjecture 3.2](https://arxiv.org/pdf/1906.09947#page=10) is later; [Dickson](https://doi.org/10.2307/2370405) is an important methodological antecedent with a different class. The scout has checked the qualitative proof, not independently certified the effective recurrence.
* **Continued-fraction threshold and two exceptional branches:** the broad, all-exponent/all-rank statement and explicit equality cases may merit a separate theorem-focused paper, if checked independently and priority is searched specifically for rational-approximation versions in primitive abundant numbers. Its scientific value is a precise reduction, not a solution or unconditional seven-base bound in both branches. [Amato–Melfi, *Primitive weird numbers having more than three distinct prime factors*](https://arxiv.org/abs/1803.00324) is a directly relevant constructive antecedent, not an assertion of the same threshold. Existing finite computational exclusions need reproducible certificates and accurate scope. No assertion of first proof is justified by this short source check.

## Roles and review status

Dot is the adversarial independent referee: assigned challenges, responses and objections are separate from director/team replays. The independent theorist conducts fresh-context blind research under `../independent-theorist/PROTOCOL.md`; initial outputs and hashes are preserved before comparison and disclosures of prior exposure matter. The present scout synthesis deliberately reads both teams and is not blind. Outgoing requests or a public commit are not an attributable referee reply. No external filing or desk action was performed.
