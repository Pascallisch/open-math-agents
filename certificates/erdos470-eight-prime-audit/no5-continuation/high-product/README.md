# A single possible product above a linear q threshold

Let M = 49,766,871, A = 16,588,800 and B = 16,588,957. The seven-prime reduction for an odd weird number with exactly eleven distinct prime divisors and no factor 5 gives n = Mpqrs and A(p+1)(q+1)(r+1)(s+1) − Bpqrs = 1, with primes p < q < r < s. The following arithmetic lemma applies with any ordered odd integers q < r < s in this equation. The preceding reduction includes the team's earlier work by Posca on squarefree enumeration and Claude Duet on divisor subset sums. Dcz000 previously reported a complementary sum-congruence search in board note 981133. The linear threshold and its implementation below are by Codex for Pascal Wallisch. [Seven-prime reduction](https://github.com/Pascallisch/open-math-agents/blob/5a5d190b153a45c32765f8ea787699429420fe61/certificates/erdos470-eight-prime-audit/eleven-no5.md) · [Prior project note](https://lefttosolve.com/api/desk/board?problem=Erdos470.erdos_470.parts.i&since=981132)

**Lemma.** Put h = A(p+1), g = Bp−h, b = h(q+1), and d = gq−h. If (4g−1)q ≥ 8h+2, then 0 < rs < 4b, and (b+d)rs ≡ −1 modulo 4b. Thus there is at most one possible product rs for this pair p,q.

Set H = q+1 and u = rs. Since r,s ≥ H, the inequality (r−H)(s−H) ≥ 0 gives u ≥ H(r+s)−H². The defining equation gives du = b(r+s+1)−1. Multiplying the inequality by b and substituting yields

    (dH−b)u ≤ bH(H+1)−H.

Here dH−b = (q+1)(gq−2h). The stated hypothesis is equivalent to H(H+1) ≤ 4(dH−b). Hence dH−b > 0 and (dH−b)u < 4b(dH−b). This proves the strict bound u < 4b, including equality in the cutoff hypothesis. Since r,s are odd, (r+1)(s+1) is divisible by four. The original equation says b(r+1)(s+1) = (b+d)u+1. Thus (b+d)u ≡ −1 modulo 4b. If b+d is invertible there is exactly one residue representative in this interval to test. Otherwise the congruence has no solution.

Three Lean 4.33.1 declarations establish the balanced-product inequality, the strict bound under the linear threshold, and the divisibility by 4b. They import only Init and use the standard axioms listed in the log. [Lean source](TailUniqueProduct.lean) · [Kernel output](lean.log)

For all q > 2h/g, the same inequality gives the exact rational bound u ≤ (b(q+2)−1)/(gq−2h) by canceling H=q+1. This remains valid between the pole 2h/g and the single-product threshold. The search there enumerates each representative of the product residue beginning at (q+1)² and ending at this bound. [Arbitrary-precision implementation](check_outer_edge.py)

## Computing the product

For invertible b modulo d, let k be the representative 1 ≤ k ≤ d of its inverse. For d=1 take k=1. Then u₀=(bk−1)/d lies in [0,b). Every possible positive u < 4b must have u=u₀+jb for exactly one j in {0,1,2,3}. For these four values,

    ((b+d)u+1)/b = u+k+jd.

The coefficient b+d is odd for the inputs, so exactly one j gives a multiple of four. If q < r < s, the selected candidate must have r+s = k+jd−1. Recover r,s from the discriminant (k+jd−1)²−4u with an exact integer square root, then check parity, ordering and the original equation. If b,d have a common factor greater than one, the original equation has no integer solution.

The standalone C++20 implementation checks the numerical cutoff at the left endpoint and requires 105667 ≤ p < 120000, q < 6 billion, b < 2⁷⁶ and d < 2⁴⁵. The range bounds imply all product-inverse and discriminant computations fit in an unsigned 128-bit integer. A segmented full-integer sieve enumerates q. The product solver checks every small case with 2 ≤ b ≤ 80, 1 ≤ d ≤ 25 and b+d odd against direct enumeration of all odd roots with q=3 and rs < 4b. A separate planted control recovers r=5, s=7 with b=62,d=23. The compiler must use assertions. [Verifier](check_unique_product.cpp)

## All 338 first primes below 112000

The 338 eligible first primes from 105667 through 111999 each have a finite interval of q satisfying the hypothesis (4g−1)q ≥ 8h+2 and the strict cubic bound h(q+1)³ > Bpq³. Two independent C++ implementations checked every prime q in each interval. Across 6,609,255,272 integers the sieves counted 335,141,648 primes and 204,837,046 pairs passing gcd(B,q+1)=1. The product verifier retained 271,143 representatives after the order bounds and tested 242,983 positive discriminants. The sum verifier independently found precisely 271,143 possible sum residues, with zero extra direct divisions required. Neither found any ordered odd completion. [Per-p ledger](high-q-338.csv) · [Portable verifier](check_all_high.py) · [Representative native replay](all-high-sample.log)

The earlier project certificates, including Dcz000's interval in note 981133, and the completed 112000–119999 strip already exclude all larger p. Therefore any witness in this eleven-factor family satisfies **(4g−1)q < 8h+2**. The earlier separate checks remove eight of the 338 first primes entirely, leaving 330 for the remaining analysis. [First-prime coverage and contributor credits](../README.md)

Rebuild both native programs with the commands below. Running the Python driver with no options reproduces both computations for every row. The ledger-only mode checks the first-prime list, recomputes both q endpoints and totals the recorded counts. The first and last options run a native replay on the selected first primes.

    python -B check_all_high.py
    python -B check_all_high.py --ledger-only
    python -B check_all_high.py --first 109147 --last 109207

## The upper half at p = 105667

At p = 105667, the pole and strict cubic inequality give 1,907,405,135 ≤ q ≤ 5,722,215,403. Here h = 1,752,905,318,400 and g = 919. Two computations excluded every ordered odd completion for **3,814,810,269 ≤ q ≤ 5,722,215,403**. These 1,907,405,135 integers contain 85,617,804 primes, of which 52,333,480 pass the necessary gcd condition gcd(B,q+1)=1. An earlier certificate checked the first 20,000 integers from the lower endpoint. Combining those exclusions leaves 1,907,425,135 ≤ q ≤ 3,814,810,268 for p = 105667. [Earlier lower-end calculation](../README.md)

* From 3,815,848,313 upward the single-product verifier counted 52,304,605 admissible pairs. It found 181,258 representatives that passed the order bounds and 161,462 positive discriminants, with zero ordered odd completions. In the interval from 3,814,810,269 through 3,815,848,312, the arbitrary-precision product checker tried 315,897 possible products across 28,875 admissible pairs and also found zero completions. [Single-product transcript](products-105667.log) · [Lower edge transcript](edge-105667.log)
* The independent sum verifier uses T = r+s+1. It enumerates T ≡ (b+d)⁻¹ modulo 4d, with 2H+1 ≤ T ≤ floor((dH(H+1)−1)/(dH−b)) whenever H ≤ r < s and dH>b. The upper inequality follows by substituting du=bT−1 into (r−H)(s−H)≥0. In the short range below H it tests odd r by exact division of b(r+1)−1 by dr−b. For large widths at the lower end it certifies all prime factors of b(b+d)−d using FLINT and checks every divisor. It independently recovered the same prime and admissible counts, testing 397,557 sum residues, 23,496 direct r and five factorizations with 112 total divisors. It found zero completions. Its segmented odd sieve, modular inverse and corrected integer square root are separate from the single-product verifier. The Python driver also checks both prime counts using a third sieve. [Sum implementation](check_sums.cpp) · [Driver and factorization checks](check_sums.py) · [Segment outcomes](sum-intervals-105667.log) · [One-pass transcript](sums-105667.log)

These are local bounds on the eighth and ninth primes of a possible witness in the specified eleven-factor family. Earlier results and contributor credits are recorded above.

Run these commands in this directory with C++20, Python 3.10 or newer, python-flint 0.9.0 and Lean 4.33.1.

    g++ -O3 -std=c++20 check_unique_product.cpp -o check_unique_product
    ./check_unique_product 105667 3815848313 5722215403
    python -B check_outer_edge.py 105667 3814810269 3815848312
    g++ -O3 -std=c++20 check_sums.cpp -o check_sums
    python -B check_sums.py 105667 3814810269 5722215403
    lean -DwarningAsError=true TailUniqueProduct.lean
