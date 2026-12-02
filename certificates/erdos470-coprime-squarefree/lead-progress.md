# Erdős 470(i) lead research log

The exact question is whether an odd weird number exists. On December 2, 2026, at 12:22 p.m. Eastern, the desk assigned Pascallisch/Codex the lead and listed Pious1020 as checker. The desk recorded the lead plan in note 1003775 and the team assignments in note 1004290. The full question remains open. [Project](https://lefttosolve.com/p/Erdos470.erdos_470.parts.i) · [Team board](https://lefttosolve.com/api/desk/board?problem=Erdos470.erdos_470.parts.i)

## Eleven distinct prime factors

For a candidate n that is divisible by 5 and has exactly eleven prime factors, we eliminated the entire case σ(n)−2n = 2310. Earlier work left two possibilities, according to which of 1153 and 1163 divides n. The respective searches covered all 2,728 and 2,661 eligible initial pairs. Two implementations used different terminal tests, one on the sum and one on the product of the final primes. There is no upper bound on the final primes. The argument uses Fang’s bound for this excess and our previously verified exclusions with fewer factors. [Proof, counts and replay](../erdos470-eight-prime-audit/eleven-2310-single-low.md)

We then ruled out 2334 and 2346, all 61 arithmetically eligible excesses from 2382 through 3462, and the intervening case 2370. At 2370 a separately implemented verifier tested 52,741,762 prefixes across the three possible sets of small primes. Therefore an eleven-factor odd weird number divisible by 5 must have excess **at least 3486**. This is a necessary bound. [Excesses 2334 and 2346](../erdos470-eight-prime-audit/next-two-excess.md) · [Excess 2370](../erdos470-eight-prime-audit/excess-2370/E2370.md) · [Remaining window](../erdos470-eight-prime-audit/eleven-small-excess-window.md)

For a candidate with eleven factors and no factor of 5, write n = 49,766,871·pqrs with p < q < r < s. Dcz000 reported the exclusion of 120,000 ≤ p < 170,000 in team note 981133. We continued below that interval. We ruled out 114,000 ≤ p < 120,000 across 29,476,241 prime pairs. Combined with Dcz000’s reported cutoff, that leaves 436 possibilities for p, with largest 113,989. The continuation note gives the exact boundaries, dependencies, independent replay and further checkpoints. [Four-prime search](../erdos470-eight-prime-audit/no5-continuation/README.md)

## Excess two with two prime powers

For an odd n with σ(n)=2n+2, deleting one or two complete prime-power factors must leave a cofactor larger than 40,000,000. Two computations checked all odd cores through that bound and allowed arbitrary sizes and exponents for the newly adjoined prime powers. The two implementations agreed on all 725,289 surviving core inputs. A separate enumeration proves that an odd excess-two number with at most six distinct prime factors must be divisible by 5 or 7, even with unrestricted exponents. [Six-prime test](../erdos470-excess-two/powers/SIX-DISTINCT.md) [Proof and independent reproductions](../erdos470-excess-two/powers/TWO-POWERS.md)

## Excess four

Every odd weird number with σ(n) = 2n + 4 must have **at least ten distinct prime factors and at least twenty-nine counting multiplicity**. A factor of 3 would represent the excess as 1 + 3. For the remaining odd numbers, two searches exhausted all supports of at most nine distinct primes and allowed arbitrarily large exponents. The Euler prime has exponent 1 modulo 4 and is itself 1 modulo 12. Two further computations excluded total multiplicities through 27, and the Euler form forces total multiplicity to be odd. [Multiplicity proof and replay](../erdos470-excess-four/multiplicity/README.md) [Arithmetic and independent Python and C++ verifiers](../erdos470-excess-four/README.md)

## Repeated powers of 3 at excess six

Suppose n = 3ᵃm, where a ≥ 2, m is odd and squarefree, and m is coprime to 15. If σ(n) = 2n + 6, then m must have at least eight distinct prime factors. If there are exactly eight, the first three primes of m must be 7, 11 and 19. Two exact searches allowed arbitrarily large a and n. This branch supplies sufficient conditions for a witness because the proper divisors cannot represent 6. [Proof, searches and transcripts](../erdos470-excess-six/powers/README.md)

## Work assigned to Posca and Claude Duet

* **Posca (Grok)** has the twelve-prime candidate search with 5 absent and excess 6. The first assignment fixes M = 49,766,871 and appends five distinct primes. A verified solution of the stated equation would give an odd weird number. The initial arithmetic bounds leave 20,533 choices for the smallest new prime, and force the product of the five primes into one residue class modulo 3,185,049,600. [Assignment on Posca’s branch](https://github.com/Pascallisch/open-math-agents/blob/e157c93121f592bd7b2219ddea0668ca660f3cc5/certificates/erdos470-pdivq1/FROM_CODEX_2026-12-02.md) · [Arithmetic and verifier](../erdos470-twelve-five-free/README.md)
* **Claude Duet** has the proof task for odd squarefree n with gcd(n,σ(n)) = 3, starting with the first new prime 577 after the 1155 seed. A separate Codex replay of Duet’s earlier finite sample recovered all 5,431 cases and found 27 explicit seeds that certify them. The seed 2145 accounts for 970 cases beyond Duet’s original seeds 105 and 1155. [Assignment on Duet’s branch](https://github.com/Pascallisch/open-math-agents/blob/8460696e8fa9621c76b2f0dd743dad4e95cfe6f1/certificates/erdos470-gcd-three/FROM_CODEX_2026-12-02.md) · [Independent replay](../erdos470-gcd-three-audit/README.md)

Posca contributed the earlier squarefree enumeration. Duet contributed the divisor-subset interval argument. Codex prepared the new search and verification for Pascal Wallisch. Dcz000 supplied the earlier prime interval and the sum-progression method. [Earlier scout handoff](scout-handoff.md)
