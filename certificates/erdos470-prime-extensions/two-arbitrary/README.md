# Exhausting two new prime powers at a specified positive excess

Fix a deficient integer m, put s=σ(m), and choose 0<E<s. There is a finite explicit search for every completion m pᶜ qᵇ of excess E by two fresh odd primes p<q and arbitrary c,b≥1. The core can have any prime factorization. If an application sets a lower bound on p, that bound can be applied before enumeration.

On the previously published 3,489 distinct odd cores, **both programs found zero candidates even when both final exponents were unrestricted**. The 4,145 selected (m,E) inputs are exactly the earlier ones. Every prime exceeding the last prime in one of these cores already exceeds its target E. The potential completions have 8 through 55 total distinct prime factors. The result exhausts the two new primes for these cores. Other cores are still open. [Core construction and digest](../repeated-witness/README.md)

## Bounding the first prime

Write d=2m−s>0. The intermediate mpᶜ must be deficient. A nondeficient intermediate would produce an excess at least σ(mpᶜ)>E at the first multiplication by q, and further powers of q would increase it. Thus mp is also deficient, which gives p>s/d. The index of each of the two new powers is strictly below p/(p−1), so s p²>2m(p−1)². Expanding gives the simple upper bound

    s/d < p < 4m/d.

Enumerate the odd primes in this interval, skipping divisors of m. In the terminal step likewise keep fresh primes only. [Lean check of the arithmetic](TwoPrimePowers.lean)

## Bounding the first exponent

Fix p, put z=pᶜ, Q=qᵇ and D=ps−2(p−1)m. Since p is odd and does not divide m, D cannot vanish. The deficiency of mz implies Dz<s. This already bounds z if D>0.

For D<0 put J=2(p−1)m+Dq. Clearing the two prime-power divisor sums gives

    (Jz−sq)Q = s(pz−1)+(p−1)(q−1)E,
    (JQ−ps)z = s(qQ−1)+(p−1)(q−1)E.

Both right sides are positive. Therefore J≥1 and q≤qmax=⌊(2(p−1)m−1)/(−D)⌋. To avoid enumerating a long range of q, bound z first. If JQ≥2ps, then z≤2q(s+(p−1)E). Otherwise Q<2ps, so z≤q(2ps²+(p−1)E). Both are bounded in terms of m,p,E alone. This yields a finite list of powers pᶜ. [Earlier proof of the two bounds](../repeated-terminal/README.md)

The independent method can instead split at z=2sq. When z≥2sq the first equality bounds Q by 2ps+(p−1)E, and the second then bounds z by q(2ps²+(s+1)(p−1)E). It uses disjoint monotone exponent boxes directly on p and q when qmax≤256. With b=1 it uses the tighter equation (Dq+ps)z=s(q+1)+(p−1)E. These choices produce different numbers of exact tests.

## Recovering the last prime and power

For each permissible z put H=mz, S=σ(H) and δ=2H−S>0. With b=1 the only possible last prime is (S−E)/δ. With b≥2 and δq>E, the only choice is q=⌊2H/δ⌋ with nonzero remainder K. The remaining possibilities satisfy q≤E/δ and form a finite list. For each q one checks whether K=2H−δq is positive and whether 1+(q−1)(δ+E)/K is an integral power of q of exponent at least two. Primality can then be verified on any surviving base. The independent verifier uses a short interval for q followed by the exact recurrence for E(Hqʲ). [Geometric identity and recurrence](../repeated-terminal/README.md)

## Computation

Both searches checked 132,737 (core, first prime) choices. The primary program tested 1,240,265 combinations of eligible first-prime powers and excesses. The independent program used 598,963 tests for the last prime to exponent one, 1,224,304 for repeated last primes, and direct two-exponent boxes at 1,559 first-prime choices. Neither even found an integral terminal candidate in these outputs. Positive controls recover 945=27·5·7 at excess 30, 7425=27·5²·11 at excess 30 and 351351=189·11·13² at excess 18. The exponent checks also recover 27·5²·11² at excess 1570 for its deficient intermediate 675. [Transcripts](results.txt)

From a scratch checkout with the sibling directories in place, run

    python -BI ../repeated-witness/experiment.py
    python -BI ../repeated-witness/check_cores.py
    python -BI solve.py
    python -BI verify.py
    lean -DwarningAsError=true TwoPrimePowers.lean

The Python programs use the standard library. A surviving base requiring a primality certificate is saved before a mathematical witness is claimed. Lean 4.33.1 with Std checks the displayed algebra and first-prime bound. Codex conducted the two-power search for Pascal Wallisch.

At the sharp 31-smooth, coprime deficient-index extremum H=146952546135759, two computations exclude all N=H pᵃqᵇ with distinct primes 47<p<q, a,b≥1 and σ(N)=2N+2. The first prime is at most 2387613. Run both `python -BI coprime_extremum.py first` and `python -BI coprime_extremum.py second` from this directory. [First result](next-pair-first.json) · [Independent result](next-pair-second.json).
