# Searching for the fourth odd prime in N+1

This construction assumes odd squarefree N, σ(N)=2N+2 and the exact set of odd prime factors of N+1 equal to {3,7,19,λ}, for a fourth prime λ. Other possible four-prime sets remain open.

For λ≥100,000, the proof of the [three-prime cutoff](README.md) gives a uniform upper index below 2.001531. All candidates must therefore include 5 and each of these twelve prime bases congruent to one modulo five.

    11, 31, 41, 71, 151, 191, 251, 431, 881, 911, 971, 1151

In fact deleting even the largest of them reduces the upper bound below two. The starting smooth-product estimate for {3,7,19} must allow the added λ. The reciprocal mass of even shifts containing λ is at most D({3,7,19})/(λ−1), since its exponent is at least one. This gives the uniform bound for the entire infinite tail. One uses smaller compulsory lists on the intervals starting at 1000, 2500 and 10000. The precise bounds appear in fourth-character.json.

Let B be the matrix of fifth-power character coordinates of 2,3,7,19 at the twelve probes. Its first four rows have rank four. If x records the old exponents of N+1 and e the exponent of λ, the equations are Bx+c(λ)e=0 in the field of five elements. Necessarily e≠0 modulo five, since e=0 would force x=0, N+1 a fifth power and 25|N. Thus c(λ) must be a column combination Bv, with v=−x/e unique. At the independent modulus 25 the character of λ must differ from the same combination of the old characters. Otherwise (N+1)⁴≡1 mod 25, and N+1≡1 mod 5 then gives 25|N.

Among reduced prime residue classes modulo the product of the twelve probes and 25, the character columns are uniform by the Chinese remainder theorem. The twelve-component column must lie in a four-dimensional subspace and the final component can take four of its five values. The fraction passing these necessary tests is 4/5⁹, or 2.048 per million. This is a fraction of congruence classes. Meeting the tests still leaves the exact divisor-sum equation to solve.

Team Existence searched all 3,000,966 primes from 1,000 through 50,000,000, and tightened the set of compulsory probes for each prime that passed its interval test. The director independently regenerated the prime intervals with a segmented sieve and checked multiplicative fifth-power residues directly. The following eleven values pass these particular tests.

    2241949, 3537733, 4818469, 9684133, 16533689, 17788577,
    20939983, 24323777, 33633547, 40612651, 49745123

    python -BI fourth_character.py
    python -BI search_fourth_primes.py 1000 50000000
    python -BI fourth_audit.py

Team Existence derived the fourth-prime extension and found the eleven remaining shifts. The director independently derived the uniform bound and replayed the residue enumeration. These are values of one prime parameter. At this stage only the compulsory prime bases have been used.

## All fourth primes through 50 million are excluded

For each of the eleven remaining λ the compulsory rows fix the vector v. At **every** optional prime base p≡1 mod 5, a mismatch cₚ(λ)≠Bₚv forces p to be absent. Delete all known mismatching factors (p+1)/p from the upper index, retaining the entire infinite tail. For each of the eleven values the result is strictly below 1.997. Thus none can occur.

Below 1,000 it suffices to examine every nonzero vector of the five exponents in N+1 modulo 5, up to a nonzero scalar. There are (5⁵−1)/4=781 projective classes. Whenever omitting 5 would cause deficiency, the zero vector is impossible because it would give 25|N. A nonzero vector whose character at 25 vanishes is also impossible, since N+1≡1 mod 5. For each other vector, delete any prime with nontrivial character at that vector. The index bounds or these deletions exclude every one of the 164 eligible small primes. For comparison, the same director computation on {3,13,19,29} retains six projective classes.

**Conclusion.** If N is odd and squarefree, σ(N)=2N+2, and the set of odd prime divisors of N+1 is exactly {3,7,19,λ}, then λ>50,000,000. The input may have arbitrarily many prime divisors and the five exponents in N+1 are unrestricted. In total 3,001,130 eligible fourth primes were excluded. No size bound on N is used.

    python -BI optional_fourth.py 25
    python -BI small_fourth.py 7 5 999
    python -BI fourth_exclusions.py

Team Existence found the optional-prime obstruction and carried out both enumerations. The director independently used direct modular powers, a different normalization of the character classes, a segmented prime sieve and an exact reciprocal bound for the tail. The [mandatory-row replay](fourth-audit.txt) and [final exclusions](fourth-exclusions.txt) record the independent counts.
