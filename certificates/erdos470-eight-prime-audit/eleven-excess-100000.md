# Excess exceeds 100,000 in the eleven-factor case divisible by 5

If an odd weird number n has exactly eleven prime factors and 5 divides n, its excess E=σ(n)−2n is **at least 100,002**. This lower bound includes every integer through 99,999. There is no restriction on the size of n or of its largest prime. The 5-free eleven-factor family has a different excess and is treated separately. [Eleven-factor structure](ELEVEN.md)

## Coverage

| Excess range | How the range is settled |
| --- | --- |
| Below 2310 | Write n=1155u. All eligible smaller excesses occur as subset sums of the divisors of 1155, and their complements would sum to n. [Core subset sums](eleven-1155-excess-2310.md) |
| 2310 | The small divisors force 1153 or 1163. All three possible choices of these factors have been excluded. [Both primes](eleven-2310-both-low.md) · [Exactly one prime](eleven-2310-single-low.md) |
| 2311–2369 | The only admissible excesses are 2334 and 2346. Both searches exclude their one possible small prime and six remaining primes. [Proof and replay](next-two-excess.md) |
| 2370 | Two implementations exclude every completion with 1213 alone, 1223 alone, or both. [Certificate](excess-2370/E2370.md) |
| 2371–3485 | The 61 admissible excesses are exactly those from 2382 through 3462. The independent product traversal checked over seven million terminal prefixes. [Proof and replay](eleven-small-excess-window.md) |
| 3486–99,999 | This continuation exhausts all 5,362 admissible excesses. The two terminal-pair methods cover arbitrarily large final primes. [Range verifier](check_eleven_excess_prefixes.py) |

Here e=E/6=384σ(u)−385u is a positive integer coprime to 6, so E≡6 or 30 modulo 36. The largest admissible value below 100,000 is 99,978, and the next is 100,002.

## The continuation

All seven primes of u are distinct and at least 389, with the first at most 2297. Because 389²>99,999, every divisor of n up to E contains at most one of these seven primes. Let S be the subset sums of the divisors of 1155. When a small prime p≤E is added, the newly available small divisors are p times divisors of 1155. If U is the previous set of attainable sums, the updated set up to E is the union of all U+p·s for s∈S. Any branch attaining E is excluded, together with all supersets of its small primes.

For a known product z of tail primes put A=384σ(z), B=385z. With r remaining primes, a new least prime p needs A(p+1)ʳ>Bpʳ for the number to be abundant. These bounds decrease with p after division by pʳ, so a failed bound excludes that prime and every larger choice at the node. In addition gcd(Bp,A(p+1)) must divide e. Every exact set of primes ≤E is tested, including the possibilities of zero or one larger prime. There must be at least one prime ≤E by the 2297 bound. The range verifier uses the published congruence and size bounds for the large-prime search. Fang's n≥10²⁸ result applies since E<10¹⁴. [High-prime arithmetic](next-two-excess.md) · [Fang, Theorem 1.2](https://arxiv.org/abs/2207.12906)

In the final pair equation with D=B−A, the last two primes satisfy Dxy=A(x+y+1)−e. The first method uses a congruence for x+y. The second uses the product xy and an exact square-discriminant test. Both exhaust the range with integer arithmetic. Run these commands in this directory with Python 3.9 or later and assertions enabled. The default output gives one summary per run; adding `--verbose` prints each excess.

    python3 -I -B check_eleven_excess_prefixes.py 3486 99999 --method sums
    python3 -I -B check_eleven_excess_prefixes.py 3486 99999 --method products

Codex prepared this continuation for Pascal Wallisch using the team's earlier squarefree and subset-sum certificates, including the work of Posca and Claude Duet.
