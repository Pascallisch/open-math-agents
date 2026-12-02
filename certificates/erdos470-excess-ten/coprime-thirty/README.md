# The smallest coprime squarefree abundant number with all primes at least seven

For squarefree n with gcd(n,30)=gcd(n,σ(n))=1, the smallest abundant n has **143 digits and 61 distinct prime factors**. Every abundant number in this class has at least 61 factors. With arbitrary odd exponents, the corresponding minimum falls to **38 distinct prime factors**, with a least possible product of distinct prime factors of about 5.25744 × 10⁷⁸. The minimum radical and the minimum factor count are attained on the same support in each case. With arbitrary odd exponents, minimizing the value of n itself gives a separate 96-digit integer with 42 prime divisors. It is semiperfect: 40 distinct proper divisors sum to its excess. [Exact minimum, two verifiers and a divisor certificate](independent/README.md) The exact numbers and prime factorizations are in the [transcript](minimum.txt).

These results apply to an odd candidate of excess ten coprime to 30, because σ(n)=2n+10 then forces gcd(n,σ(n))=1. Using the exact equation, two searches prove n>10¹⁶⁰ for a squarefree solution coprime to 30. [Exact excess-ten size bound](EXACT-TEN.md) The coprimality bounds themselves apply to abundance at any excess. At excess ten, coprimality to 3 excludes both partitions 1+9 and 3+7 of the excess, so any actual solution in this class would be weird. The 143-digit squarefree minimizer and the 176-digit odd-exponent control are both semiperfect. In each case an explicit subset of proper divisors sums to the excess, using 60 and 68 divisors respectively. Taking the complementary proper divisors gives the number itself. [Subset verifier](semiperfect_controls.py) · [Transcript](semiperfect.txt)

## Bounding every possible support

If q occurs to an odd exponent a, then q+1 divides σ(qᵃ). Thus a pair of distinct primes p,q with p dividing q+1 cannot occur in the support. For squarefree numbers this is the full coprimality condition. To obtain necessary bounds when all exponents are odd, use the limiting multiplier q/(q−1), which strictly exceeds the actual σ(qᵃ)/qᵃ. The squarefree multiplier (q+1)/q and the limiting multiplier both decrease with q.

In any set of available primes, form the shortest ascending prefix whose product of multipliers exceeds 2. Any abundant support drawn from this set must have at least as many elements, and its radical (the product of its distinct primes) is at least the product of that prefix. If the two bounds cannot improve either current minimum, the calculation discards the region. If the prefix is compatible it realizes both relaxed bounds in that region. Otherwise choose one prime with a conflict in the prefix. Every actual support either omits that prime or omits all its neighbors. The two resulting regions cover all possibilities. The table supplies the smallest primes needed in every region. The calculation raises an exception if the table is exhausted, so it imposes no maximum on primes of a candidate.

The squarefree search visits 167 regions and the odd-exponent search visits 61. The attaining squarefree integer is checked directly by multiplying its primes and their successors. For the odd-exponent case, both calculations also construct actual abundant choices of exponents, checking the divisor sum and gcd by exact integer arithmetic. The independent check exhibits a 176-digit example on the minimizing support; the minimum stated here is for its radical. Its alternate choice of exponent 81 on all 38 primes also works.

The independent calculation considers the smallest available prime at each step and branches on including or omitting that prime. It checks the count and radical budgets separately. [Independent method and controls](independent/README.md)

    python3 -BI minimum.py
    python3 -BI independent/prefix.py
    python3 -BI semiperfect_controls.py --list

Codex prepared and independently verified the computation for Pascal Wallisch. [Main program](minimum.py)
