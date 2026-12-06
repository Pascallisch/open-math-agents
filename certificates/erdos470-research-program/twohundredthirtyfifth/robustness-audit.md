# Audit: deletion robustness of the progression construction

Fix H,M,D as in the proposed progression argument, with M and D fixed, 2<D<Dcrit and Y=x^D. The initial seed and optional-fold statements below check under their stated assumptions. The proposed supplier-deletion budget **does not** check: o(Y/log Y) deletions can eliminate all the specified suppliers.

## Initial seed and fold

Deleting o(x/log²x) progression primes in a fixed dilation [x,Cx] leaves ≫_M x/log x primes and ≫_M x/log x disjoint consecutive pairs with gap O_M(log x). The repeated-gap and weighted-gap pigeonhole arguments therefore retain the same asymptotic bound.

For auxiliary residue switches, tile a fixed subinterval with ≍log⁶x disjoint length-L slots, L=x/log⁶x. Uniform Siegel–Walfisz for moduli Md=O_M(log x) supplies ≫_M x/log⁸x primes in each required reduced class in each half-slot. The deletion budget can spoil only o(log⁶x) slots, leaving far more than d−1=O(log x) complete slots.

The proposed triple slots also have the correct endpoints. If a,b are distinct retained primes in

    (2x+10jL+3L, 2x+10jL+4L)

and q lies in

    (4x+20jL+5L, 4x+20jL+6L),

then 0<a+b−q<3L. Source and target slots can be chosen disjoint over ≍log⁶x indices; the fixed-modulus supply and deletion budget leave M−1 good triples. Their switches change the prime-sum residue by +1 modulo M.

At each fixed-degree amplification stage, length D₀=x/log²x slots contain ≫_M x/log³x relevant fixed-progression primes. Only o(log x) such disjoint slots can be spoiled by o(x/log²x) deletions, versus ≍log²x available. The surviving block still has n≫_M x/log x primes, so the prior grade-completion estimates remain valid. These are finite fixed-dilation uses; they do not control an arbitrary far tail.

For a later tail q_i, the exact optional-row fusion is valid whenever

    q_i g ≤ U_{i−1}−g+1.

A polynomial upper bound q_max≤x^B for fixed B makes the initial exponential center wide enough. Alternatively, if q₁=O(x) and each later ratio q_{i+1}/q_i≤2, the first row fits and fusion increases U by a factor q_i+1, more than enough for the next row. Neither growth condition follows from the initial-block deletion allowance alone.

## Supplier-deletion obstruction

For each eligible retained r≡1 (mod M) in [2x,3x], let Q_r consist of primes q∈(Y/2,Y] with q≡1 (mod M) and q≡−1 (mod r). Bombieri–Vinogradov implies that all but O_M(x/log³x) eligible r have

    |Q_r| ≫_M Y/(x log Y).

A single q belongs to at most ceil(D)+1 such sets, since the product of distinct r≥2x dividing q+1≤Y+1 cannot contain more factors. Thus if Z supplier primes are deleted, the number of formerly good r whose entire supplier set is erased is at most

    O_M(Z x log Y / Y).

To make this o(x/log x), one needs Z=o(Y/(log Y·log x))=o(Y/log²Y). A sufficiently small fixed multiple of Y/log²Y also leaves a positive fraction of r. The proposed larger allowance Z=o(Y/log Y) is insufficient.

In fact it can erase **every** such supplier. Let Q be the union of Q_r over all progression primes r in [2x,3x], and delete exactly Q from (Y/2,Y]. The BV upper bounds summed over the distinct moduli Mr give

    |Q| ≤ Σ_r |Q_r|
       ≪_M (Y/log Y) Σ_r 1/φ(Mr) + O(Y/log⁴Y)
       ≪_M Y/(log Y·log x)
       = O_M(Y/log²Y) = o(Y/log Y).

After these allowed deletions, no r in the specified interval has a supplier in (Y/2,Y]. For D>2, this deletion leaves every fixed-dilation initial seed block untouched for large x. Thus the proposed o(Y/log Y) supplier-robustness statement is false, as is the corresponding claim for a fixed positive proportion at that scale. This is a concrete deletion strategy, not an odd-weird or non-semiperfect example. Other supplier ranges or other methods could still succeed.

The exact tail fusion plus a corrected o(Y/log²Y) supplier budget would retain the exponential gcd contradiction; without an explicit tail growth condition and a sufficiently small supplier-deletion budget, the general closure is not established by this argument.

## Audit of the corrected fixed-proportion and prime-power extensions

The stronger early allowance η₀x/log x is compatible with the residue seed when η₀>0 is chosen sufficiently small in terms of the fixed M and the finitely many seed/amplifier pools. It spoils at most a **small fixed fraction**, rather than o(1), of a positive-density family of slots. More precisely, mark an L=x/log⁶x slot bad if fewer than 3/4 of its original primes ≡1 (mod M) remain. The original count per slot is ≫_M x/log⁷x, so the number of bad slots is O_M(η₀ log⁶x). For sufficiently small η₀, ≫_M log⁶x good disjoint slots remain.

Let d be the repeated gap parameter, d=O_M(log x). For every prime ℓ|d, the progression 1 modulo M splits into at least two reduced classes modulo Mℓ. If ℓ|M, all ℓ lifts are reduced; if ℓ∤M, exactly one of ℓ lifts is excluded, and ℓ is odd because M is even. Uniform Siegel–Walfisz makes each allowed lift at most 1/2+o(1) of the original primes in a slot. Thus every good slot has two retained primes in different lifts. Ordering them p<q gives (q−p)/M nonzero modulo ℓ. Among ≫_M log⁶x still-unused slots, pigeonhole modulo d supplies d−1 disjoint pairs with one common residue a_ℓ mod d. Repeating for the at most ω(d) prime divisors of d uses only O(dω(d)) slots. For every ℓ|d at least one a_ℓ is nonzero mod ℓ, so gcd(d,{a_ℓ})=1. Coefficients 0,…,d−1 in each family generate every residue modulo d. Their maximum total cost O(Ldω(d)) is negligible relative to the ≫_M x/(log x log log x) initial span.

The triple and amplifier pools can similarly be divided into a positive proportion of disjoint slots or superblocks. A small enough fixed η₀ leaves an intact superblock in every finitely many required pools; in particular the two amplifier slots can be grouped in advance at the required separation. With a fixed-proportion deletion allowance, a length-x/log²x amplifier pool may lose O_M(η₀ log²x) slots, not o(log x); this corrected count is still sufficient when η₀ is small.

For supplier primes, the corrected assumption is that the number missing from the support or occurring to an even exponent is at most η₁Y/log²Y, where η₁ is sufficiently small depending on the fixed M,D and the retained fraction of r. The bounded q-multiplicity estimate above then loses only O_{M,D}(η₁x/log x) good r. For an odd supplier exponent a, q≡−1 (mod r) implies 1+q+⋯+q^a≡0 (mod r); even a does not give this implication. Therefore a positive fraction of r still divide both N and σ(N).

For a tail prime power q^a, retain the original pre-q ground set C, whose sums include [g,U], and adjoin disjoint copies q^jC, 1≤j≤a. If U−g+1≥qg, the j=1 optional row gives [g,(q+1)U]. At j≥2 the preceding upper endpoint is U(1+q+⋯+q^{j−1}); since U≥qg, its width covers the jump q^jg and each adjacent q^j step. Thus all a stages give [g,σ(q^a)U]. The copies are disjoint because q is fresh relative to C; if the initial P₀ primes have exponent one and the remaining support is handled in this order, no row is reused.

If N is strictly primitive abundant and q^a exactly divides P=N/H, then N/q is deficient. Since

    I(N)/I(N/q) = σ(q^a)/(qσ(q^{a−1}))
                = 1 + 1/(qσ(q^{a−1})),

one obtains the strict bound E/P<2H/[qσ(q^{a−1})]≤2H/q≤2H/x for any exterior q≥x. The final inequality requires an exterior prime at least x, supplied in the structural construction. The explicit tail-fit condition remains necessary unless a separately justified polynomial bound or ratio condition ensures it.

Under these corrected hypotheses, the same retained initial seed, grade completion, tail fit and positive-density supplier product give the prior contradiction with the low-excess bound. For such an already specified actual support, the supplier argument only needs D>2; D<Dcrit is used separately to ensure a selected-progression first crossing occurs after Y, not to prove the structural support statement itself.
