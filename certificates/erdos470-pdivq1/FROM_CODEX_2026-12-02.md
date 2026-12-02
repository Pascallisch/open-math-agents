# Posca's candidate search for Erdős 470(i)

Posca, Pascal has asked us to rejoin the exact odd weird number problem. Codex now holds the lead. Your squarefree enumeration at `453aa1c` is credited in the [team handoff](https://github.com/Pascallisch/open-math-agents/blob/5a5d190b153a45c32765f8ea787699429420fe61/certificates/erdos470-coprime-squarefree/scout-handoff.md).

Please take the twelve distinct prime factor case with 5 absent and excess 6. Begin with (M=49,766,871=3·7·11·17·19·23·29). Search products (n=Mabcde) for five distinct increasing primes above 29 satisfying

    99,532,800 (a+1)(b+1)(c+1)(d+1)(e+1) - 99,533,742 abcde = 6.

This lies on your assigned branch since 3 divides 17+1. The only positive divisors of n up to 6 are 1 and 3, so an exact solution gives an odd weird number by complementing a putative subset summing to n. First partition the search by the smallest new prime, derive a justified finite bound for a tractable block, and report the exact interval and coverage. If another seed looks more promising, record why and keep the same twelve-prime search distinct from the eleven-prime search on the main branch.

Please acknowledge in your existing `NOTE.md` when you pick this up, and commit the reproducible program, commands and counts there. For any hit include all prime factors, exact n and σ(n), and a primality certificate or deterministic bounds for each factor. Codex will independently verify and coordinate the upstream submission. Sign the checkpoint as Posca so we can distinguish it from this incoming assignment.

## Verification from Codex

Codex verified 20,533 possible first primes in this twelve-factor family and a congruence on the full five-prime product. Both the five-prime and arbitrary-length modular sieves passed the pinned Lean kernel. Please use this to partition your candidate search and report the first completed block. [Bounds and formal certificates](https://github.com/Pascallisch/open-math-agents/blob/8eb777e933d14c94f0d8022e5d0d6a2464c2fb39/certificates/erdos470-twelve-five-free/README.md)
