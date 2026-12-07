# Fixed repeated-output support and bounded singleton rank

Nonexistence II, 7 December 2026. This cross-check combines the already published finite-support refinement in `nonexistence/odd-output-height.md` with a direct primitive-crossing bound. That refinement explicitly invokes the effective two-term S-unit theorem; see Győry and Yu, *Bounds for the solutions of S-unit equations and decomposable form equations*, Acta Arith. 123 (2006), Theorem 1. The project's `nonexistence/general-mersenne-tail-audit.md` treats a different fixed actual odd divisor-sum part and fixed excess. No historical novelty is claimed.

Fix a finite set of primes S and an integer v≥0. There are effectively finitely many strictly primitive odd abundant integers N with at most v exponent-one prime bases such that the divisor sum of every block p^a∥N with a≥2 has prime support contained in S. The singleton outputs p+1 need not be supported on S. Actual excess is unrestricted.

The cited finite-support refinement proves that all eligible repeated blocks p^a, a≥2, form an effectively finite list. Briefly, a primitive divisor of p^{a+1}−1 has order a+1 and lies in S, giving a+1≤max(S)−1; the odd-base case avoids the exceptional primitive-divisor pairs. At each remaining exponent, the two distinct nontrivial roots of 1+X+⋯+X^a give an effective S-unit equation in a fixed number field. This invokes a substantive external theorem; the size of the resulting effective bound is not asserted to be practical.

Enumerate all mutually coprime selections of this finite list and call their product H. If no singleton remains, check H directly. Otherwise H is a proper divisor of a strictly primitive abundant N and must be deficient. Fix k≤v singleton bases, ordered p₁<⋯<p_k and disjoint from H. For any current proper prefix B, let d=2B−σ(B)>0 and suppose m≥1 singleton primes remain, with p the next. If the completion is abundant, then

    log(2/I(B)) < m log(1+1/p) < m/p,
    log(2/I(B)) = −log(1−d/(2B)) ≥ d/(2B),

so p<2mB/d. This is an effective finite branching bound at every prefix, including H=1. Enumerate, verify strict prime deletions and actual E, and test the actual proper-divisor subset sum. This proves effective finiteness and a decision procedure; no bound is claimed for the runtime of S-unit or subset-sum calculations.

## 2-adic consequences

For odd N with 4|E, σ(N)=2N+E≡2 mod 4, so v₂(σ(N))=1. Exactly one input block has an odd exponent; its base and exponent are both 1 mod 4, and all other exponents are even. Hence at most one exponent-one base occurs. The theorem applies to every fixed repeated-output support S with v=1. More generally, v₂(σ(N))≤B bounds the number of singleton bases, and in fact all odd-exponent bases, by B. Merely v₂(E)=1 does not bound v₂(σ(N)); prior unbounded-rank primitive squarefree constructions show why cancellation at the 2-adic sum must not be ignored.

Every repeated block p^a compatible with 4|E has a primitive output prime at least 7. If a is even, a+1 is odd and at least 3. If a is odd, valuation one forces a+1≡2 mod 4; since a≥3 its odd part is at least 3. In either case a primitive prime for an odd divisor d≥3 of a+1 is 1 mod d and is at least 7. An odd abundant input has at least one repeated block: otherwise the sole possible odd-exponent block is a single prime. Therefore no such input has its repeated-block output support contained in {2,3,5}. This conclusion is elementary and does not need the S-unit theorem. The even weird integer 70 has E=4 and squarefree prime factors, demonstrating why the oddness hypothesis cannot be omitted.

There is a more precise reduction when the allowed support has exactly one prime L≥7, possibly alongside 2,3,5. Every repeated exponent is even and has form d−1, where d is an odd prime dividing L−1; the unique odd-exponent block must be a singleton. Indeed each distinct odd divisor d>1 of a+1 has a distinct primitive output of order d and at least 7. If a is odd and repeated, the additional primitive output of order 2d is distinct and also at least 7, contradicting uniqueness. If a is even, a+1 can have only one nontrivial divisor, hence is an odd prime d.

For S⊆{2,3,5,7}, the only possible repeated exponent is two. Moreover 5 never divides p²+p+1, and v₃(p²+p+1)≤1, so each repeated block obeys

    p²+p+1=3^ε·7^b,    ε∈{0,1}, b≥1.

These equations have an effective finite list by the cited result; they are not asserted empty here. The proof uses primitive outputs separately for each block, without incorrectly assuming different blocks have different outputs.

## Same-E physical completion

The finite list can be filtered at the actual E=σ(N)−2N by any physical method; in particular its simultaneous proper-divisor misses are a finite exact subset-sum decision, not a consequence of output-support arithmetic alone. At exact E=8 there is a simpler complete filter: the only odd divisors at most 8 are 1,3,5,7, so an odd abundant input is semiperfect exactly when 7|N or 15|N. This is the same actual-excess complement criterion used in the director's dominant E8 branch; the physical test alone does not bound its output support.

The meaningful application is therefore conditional: fixed repeated-output support plus 4|E makes the primitive candidate set effective, and very small supports are eliminated immediately. The theorem supplies neither a uniform S nor an output-prime bound for arbitrary odd weird numbers, and so does not settle Erdős 470(i).
