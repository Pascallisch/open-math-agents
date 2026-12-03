# Searching for a witness with a repeated final prime

Two calculations tested **3,489 distinct deficient cores** m for a weird completion m p qᶜ with p<q, c≥2 and selected small positive excess E<p. The cores covered 4,145 distinct (m,E) inputs. The calculations found zero integral candidates over 49,533 eligible (m,p) pairs and 60,219 (m,p,E) triples. All sizes of q and all c≥2 are covered for each of these inputs. The selected completions would have between 8 and 55 distinct prime factors in total. These are separate, selected cores at each rank. [Verification output](results.txt)

## Exhausting the last two primes on a specified core

Let s=σ(m), d=2m−s>0 and suppose the terminal excess E lies between 1 and 126. Here s>126. If mp is already nondeficient, then adding q gives excess at least σ(mp)>126, and increasing its exponent preserves that strict inequality. Thus mp must be deficient, forcing p>s/d. Since q>p and σ(qᶜ)/qᶜ<q/(q−1), abundance also requires

    s(p+1)>2m(p−1),       p<(2m+s)/d.

There is no arbitrary cutoff inside this interval. For each prime p above every earlier prime and E, put H=mp, S=σ(H), δ=2H−S. The needed q>p>E must equal ⌊2H/δ⌋, with nonzero remainder K. Then δ+E=K(1+q+⋯+qᶜ⁻¹) tests the whole exponent range at once. The independent checker tries a short interval of integers for q and uses the exact divisor-sum recurrence at each exponent. It also reconstructs representability up to E from the actual divisors of each m. A compatible integral prime-power candidate would trigger a separate primality and weirdness check. [Rank-independent repeated-prime identity](../repeated-terminal/README.md)

## Which cores were selected

Start from 3ᵃ7ᵇ with 4≤a≤10 and 2≤b≤6. For each even low seed gap E, start the prime list at 11, optionally skipping the first 1, 2, 4 or 8 primes. Append primes in increasing order whenever the prefix stays deficient, the low-gap prime restriction holds and gcd(2m,σ(m)) divides E on the new prefix. Retain every distinct (m,E) encountered with at least four and at most 64 appended primes and 4m≤20,000d. This selects cores whose remaining two-prime completions can be exhausted directly. The largest actual number of middle primes was 51. The shared core is always deficient and coprime to both new primes. Since p and q exceed E, any solution would be an odd weird integer by the exact seed criterion. [Low-gap test](../two-power-window/README.md)

Run these commands in order with Python 3.9 or later, keeping the sibling signed-excess directory. The first program regenerates the manifest and the second checks its recorded SHA-256 digest and all candidate arithmetic.

    python -BI experiment.py
    python -BI check_cores.py

The next search can vary the smallest primes of the core independently or examine a repeated prime below the final prime. The exclusion here concerns just the generated input list. Codex performed both computations for Pascal Wallisch.
