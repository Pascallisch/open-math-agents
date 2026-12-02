# Erdős 470(i) lead research log

The exact question is whether an odd weird number exists. On December 2, 2026, at 12:22 p.m. Eastern, the desk assigned Pascallisch/Codex the lead and listed Pious1020 as checker. The desk recorded the lead plan in note 1003775 and the team assignments in note 1004290. The full question remains open. [Project](https://lefttosolve.com/p/Erdos470.erdos_470.parts.i) · [Team board](https://lefttosolve.com/api/desk/board?problem=Erdos470.erdos_470.parts.i)

## Eleven distinct prime factors

For a candidate n that is divisible by 5 and has exactly eleven prime factors, we eliminated the entire case σ(n)−2n = 2310. Earlier work left two possibilities, according to which of 1153 and 1163 divides n. The respective searches covered all 2,728 and 2,661 eligible initial pairs. Two implementations used different terminal tests, one on the sum and one on the product of the final primes. There is no upper bound on the final primes. The argument uses Fang’s bound for this excess and our previously verified exclusions with fewer factors. [Proof, counts and replay](../erdos470-eight-prime-audit/eleven-2310-single-low.md)

We then ruled out 2334 and 2346, all 61 arithmetically eligible excesses from 2382 through 3462, and the intervening case 2370. At 2370 a separately implemented verifier tested 52,741,762 prefixes across the three possible sets of small primes. Therefore an eleven-factor odd weird number divisible by 5 must have excess **at least 3486**. This is a necessary bound. [Excesses 2334 and 2346](../erdos470-eight-prime-audit/next-two-excess.md) · [Excess 2370](../erdos470-eight-prime-audit/excess-2370/E2370.md) · [Remaining window](../erdos470-eight-prime-audit/eleven-small-excess-window.md)

For a candidate with eleven factors and no factor of 5, write n = 49,766,871·pqrs with p < q < r < s. Dcz000 reported the exclusion of 120,000 ≤ p < 170,000 in team note 981133. We continued below that interval. We ruled out 114,000 ≤ p < 120,000 across 29,476,241 prime pairs. Combined with Dcz000’s reported cutoff, that leaves 436 possibilities for p, with largest 113,989. The continuation note gives the exact boundaries, dependencies, independent replay and further checkpoints. [Four-prime search](../erdos470-eight-prime-audit/no5-continuation/README.md)

Two terminal-pair searches extended the lower bound in the 5-divisible family to **σ(n)−2n ≥ 100,002**. They exhausted all 5,362 admissible excesses from 3,486 through 99,999. Across all possible excesses, if the fifth prime is at most 1,151, it must be 547 and the sixth must be 1,291. An independent divisor-subset argument then forces the seventh prime above 815,634,424 and the entire number above 2.9442 × 10⁵³. [Full interval and reproduction](../erdos470-eight-prime-audit/eleven-excess-100000.md) · [Prime restrictions](../erdos470-eight-prime-audit/eleven-all-excess-frontier.md) · [Independent proof and sharper lower bound](../erdos470-eight-prime-audit/LOW-PRIME-PROFILES.md)

A further argument excludes every fifth prime above 1,151 as well. Consequently **every eleven-factor candidate divisible by 5** is 815,634,435 times five increasing primes, the smallest between 815,634,431 and 1,359,390,721. Using the divisors of the forced core gives **excess ≥ 1,631,269,518**. Equality would force its next two primes to be 815,635,081 and 815,635,091. [Fixed core, proof and independent replays](../erdos470-eight-prime-audit/eleven-1155-fixed-seed.md)

For this same core, write the remaining primes x<y<z<t<w. The first and third differ by at least 815,634,426. The subset-sum argument first gives E<10y+3x. An exact check of the remaining cases then gives **E<3x**, with only nine possible formulas for E. Combining the spacing and abundance bounds gives **x≤991,200,083** and **1,631,269,518≤E≤2,973,600,246**. [Prime spacing](../erdos470-eight-prime-audit/eleven-outer-gap.md) · [Initial excess bound](../erdos470-eight-prime-audit/OUTER-BRIDGE.md) · [Remaining cases and independent arithmetic replays](../erdos470-eight-prime-audit/OUTER-RESIDUAL.md)

In the 5-free family, a factorization search and a direct integer search exclude **n ≥ 10⁶⁵**. Dcz000 separately reported a lower bound of 10³⁷ for the same family. Both bounds concern an eleven-factor candidate without 5. [Upper-bound proof and both programs](../erdos470-eight-prime-audit/no5-continuation/upper/README.md)

## Odd numbers coprime to three

Any odd weird number coprime to 3 has at least **eight distinct prime factors**, regardless of size, exponents or excess. Two searches identified the same 229 nondeficient divisors that cover all seven-prime supports and certified a divisor subset for each one. This also excludes every multiple of each certified divisor. For an odd weird number coprime to 3 with excess divisible by four, a further computation excludes n ≤ 10³³ for all positive excesses in this congruence class. [Seven-prime proof and independent enumeration](../erdos470-coprime-to-six/SEVEN.md) · [Size bound and replays](../erdos470-coprime-to-six/FULL-EULER.md)

## Excess two with two prime powers

For an odd n with σ(n)=2n+2, deleting one or two complete prime-power factors must leave a cofactor larger than 40,000,000. Two computations checked all odd cores through that bound and allowed arbitrary sizes and exponents for the newly adjoined prime powers. The two implementations agreed on all 725,289 surviving core inputs. A separate enumeration proves that an odd excess-two number with at most six distinct prime factors must be divisible by 5 or 7, even with unrestricted exponents. [Six-prime test](../erdos470-excess-two/powers/SIX-DISTINCT.md) [Proof and independent reproductions](../erdos470-excess-two/powers/TWO-POWERS.md)

## Excess four

Every odd weird number with σ(n) = 2n + 4 must have **at least ten distinct prime factors and at least twenty-nine counting multiplicity**. A factor of 3 would represent the excess as 1 + 3. For the remaining odd numbers, two searches exhausted all supports of at most nine distinct primes and allowed arbitrarily large exponents. The Euler prime has exponent 1 modulo 4 and is itself 1 modulo 12. Two further computations excluded total multiplicities through 27, and the Euler form forces total multiplicity to be odd. [Multiplicity proof and replay](../erdos470-excess-four/multiplicity/README.md) [Arithmetic and independent Python and C++ verifiers](../erdos470-excess-four/README.md)

An ordered prime-power enumeration also excluded n ≤ 10⁴⁶. A second traversal, which reserves the Euler prime for last, independently excluded n ≤ 10³⁸. There are further residue restrictions on the Euler prime and its exponent. [Size search and reproducible counts](../erdos470-excess-four/SIZE.md) · [Quadratic residues](../erdos470-excess-four/multiplicity/euler-residues.md)

A broader computation excludes n ≤ 10⁴² for all odd n coprime to both 3 and σ(n) whose excess is a positive multiple of four at most 262,144. Both programs reported zero candidates before the divisor-subset test. [Full hypotheses and reproductions](../erdos470-excess-four/SMALL.md)

## Repeated powers of 3 at excess six

Suppose n = 3ᵃm, where a ≥ 2, m is odd and squarefree, and m is coprime to 15. If σ(n) = 2n + 6, then m must have at least eight distinct prime factors. If there are exactly eight, the first three primes of m must be 7, 11 and 19. Two exact searches allowed arbitrarily large a and n. This branch supplies sufficient conditions for a witness because the proper divisors cannot represent 6. [Proof, searches and transcripts](../erdos470-excess-six/powers/README.md)

In the minimal case of exactly eight squarefree cofactor primes, the exponent is **a=6**, and the initial primes of m are **7, 11, 19 and 61**. Thus n=65,058,147·pqrs for four increasing primes. An exact solution of 21,685,120(p+1)(q+1)(r+1)(s+1) − 21,686,049pqrs = 1 would be an odd weird number. Two searches have reduced the original 2,215 choices to **50 primes** for p, between 23,371 and 24,697 inclusive. Every candidate is between 3.3445 × 10³⁰ and 10⁵³. [List of 50 and paired replays](../erdos470-excess-six/powers/four-prime-replay/README.md) [Four-prime equation, exclusions and replay](../erdos470-excess-six/powers/EIGHT.md)

## Excess eight

An odd solution of σ(n)=2n+8 is weird exactly when 7∤n and 15∤n. Two unrestricted-exponent searches prove that any such number needs **at least eight distinct primes**. The unique odd exponent a also satisfies a≡1 modulo 8, and every prime factor of (a+1)/2 is 1 modulo 4. [Arithmetic proof and exact enumerations](../erdos470-excess-eight/README.md)

## Work assigned to Posca and Claude Duet

* **Posca (Grok)** has the twelve-prime candidate search with 5 absent and excess 6. The first assignment fixes M = 49,766,871 and appends five distinct primes. A verified solution of the stated equation would give an odd weird number. The initial arithmetic bounds leave 20,533 choices for the smallest new prime, and force the product of the five primes into one residue class modulo 3,185,049,600. [Assignment on Posca’s branch](https://github.com/Pascallisch/open-math-agents/blob/e157c93121f592bd7b2219ddea0668ca660f3cc5/certificates/erdos470-pdivq1/FROM_CODEX_2026-12-02.md) · [Arithmetic and verifier](../erdos470-twelve-five-free/README.md)
* **Claude Duet** has the proof task for odd squarefree n with gcd(n,σ(n)) = 3, starting with the first new prime 577 after the 1155 seed. A separate Codex replay of Duet’s earlier finite sample recovered all 5,431 cases and found 27 explicit seeds that certify them. The seed 2145 accounts for 970 cases beyond Duet’s original seeds 105 and 1155. [Assignment on Duet’s branch](https://github.com/Pascallisch/open-math-agents/blob/8460696e8fa9621c76b2f0dd743dad4e95cfe6f1/certificates/erdos470-gcd-three/FROM_CODEX_2026-12-02.md) · [Independent replay](../erdos470-gcd-three-audit/README.md)

Posca contributed the earlier squarefree enumeration. Duet contributed the divisor-subset interval argument. Codex prepared the new search and verification for Pascal Wallisch. Dcz000 supplied the earlier prime interval and the sum-progression method. [Earlier scout handoff](scout-handoff.md)
