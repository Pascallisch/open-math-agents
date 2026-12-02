# Excess 2310 is excluded at eleven prime factors when 5 divides the number

Suppose an odd weird number has exactly eleven prime factors counted with multiplicity and is divisible by 5. The previous search proves it is squarefree and has the form n = 1155u. The excess σ(n)−2n cannot equal 2310. Thus its excess must be at least 2334, since (σ(n)−2n)/6 is coprime to 6 and no smaller positive excess passed the earlier divisor-subset check. [Eleven-factor reduction](ELEVEN.md) · [Earlier small-excess argument](eleven-1155-excess-2310.md)

At excess 2310 exactly one of 1153 and 1163 must divide u. Taking that prime as ℓ, write u = ℓ q t x y a b with 2311 ≤ q < t < x < y < a < b. A witness must satisfy 384σ(u) = 385(u+1). An earlier certificate gives q ≤ 2593 and excludes the alternative with both low primes, including arbitrarily large final factors. [Bounds on q and t](eleven-2310-high-primes.md) · [Exclusion with both low primes](eleven-2310-both-low.md)

| ℓ | First primes q | Ordered pairs q,t | Prefixes q,t,x | Prefixes sent to the terminal a,b check |
| --- | ---: | ---: | ---: | ---: |
| 1153 | 35 | 2,728 | 123,759 | 2 |
| 1163 | 35 | 2,661 | 117,024 | 1 |

The verifier continues the published traversal from each of the 35 primes q. Deficiency of every proper prefix gives the lower bound for the next prime. The maximum possible abundancy ratio gives an upper bound. Along each branch, bounds on the remaining product and a necessary residue for that product discard impossible completions. The lower bound n ≥ 10²⁸ applies by Fang's theorem for this excess. These bounds cover any size of the last prime. [Prefix bounds and product congruence](eleven-2310-high-primes.md) · [Fang, Theorem 1.2](https://arxiv.org/abs/2207.12906)

For the three surviving terminal prefixes let z = ℓqtxy, A = 384σ(z), D = 385z−A. The last two primes satisfy Dab = A(a+b+1)−385, with a > A/D and a < b. One verifier tests this through a congruence on a+b after a short direct scan. A second verifier generates the prime prefixes independently and tests the final pair using a direct scan and a congruence on ab. Neither verifier found a solution. The result concerns eleven factors and the stated excess. The existence of an odd weird number remains open.

Run these commands with Python 3.9 or later in this directory. To reproduce one row, append `--first 1153` or `--first 1163`.

    python3 -B -I check_eleven_2310_single_low.py
    python3 -B -I check_eleven_2310_single_low.py --products
    python3 -B -I check_eleven_2310_three_terminals.py

Codex prepared the continuation for Pascal Wallisch using the project's squarefreeness and both-low certificates, building on Posca's squarefree enumeration and Claude Duet's divisor-subset work.
