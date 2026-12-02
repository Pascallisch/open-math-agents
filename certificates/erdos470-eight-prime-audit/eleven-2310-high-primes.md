# First two high primes at excess 2310

Suppose an odd weird number `n` has eleven prime factors, is divisible by 1155 and has excess `σ(n)−2n=2310`. Write `n=1155u`. The seven prime factors of `u` are distinct. The subset sums of the small divisors force at least one of 1153 and 1163 to occur, and every other prime of `u` is at least 2311. Call the two smallest of these other primes `q<t`. [Small divisors and the equation for u](eleven-1155-excess-2310.md) · [Squarefreeness](eleven-squarefree.md)

| Low primes in u | Remaining range of q | Number of q | Range of t | Remaining ordered pairs (q,t) |
| --- | ---: | ---: | ---: | ---: |
| 1153 only | 2311–2593 | 35 | 2333–3119 | 2,728 |
| 1163 only | 2311–2593 | 35 | 2333–3109 | 2,661 |
| Both | 2311–3391 | 135 | 2333–7219 | 47,209 |

Every prime in each displayed first-prime range survives the checks. The table gives necessary conditions. A subsequent exact continuation excluded every pair in the third row. The first two rows remain open. [Both-low exclusion](eleven-2310-both-low.md)

## Verification

Run `python3 -B -I check_eleven_2310_high_primes.py` in this directory with Python 3.9 or later and assertions enabled. Append `--list-pairs` to print the permissible second primes for each first prime. All inequalities and congruences use integers. [Verifier](check_eleven_2310_high_primes.py)

Let `z` be the known part of `u` and put `s=σ(z)`, `m=1155z`, `S=2304s`, `D=2m−S`. Every proper divisor of the putative example is deficient. If at least two primes remain, the next prime `p` gives a deficient prefix `mp`, so `p>S/D`. When `r` primes remain, each at least `p`, abundance requires `S(p+1)^r>2mp^r`. The verifier finds the last integer satisfying this decreasing ratio by bisection and asserts that its prime sieve covers the interval. The equation `384σ(u)=385(u+1)` gives `gcd(u,σ(u))=1`, so `gcd(z,s)=1` and every remaining prime must satisfy `gcd(z,p+1)=1`. [Deficiency of proper divisors](TEN.md)

Take the first `r` eligible distinct primes above the last known prime and above `S/D` as lower bounds `b₁,…,bᵣ`. If this list exceeds the sieve, the verifier instead uses the lower bound on the next prime and successive increments of two, since the primes are distinct and odd. Their abundancy ratios bound the possible gain at this prefix. To bound the remaining product `T=u/z`, put `K=∏bᵢ` and `J=∏(bᵢ+1)`, using the first `r−1` minima. At fixed product, moving each excess above its minimum to the largest factor can only increase the product of successors. Thus `σ(T)≤J(T/K+1)`. Substitution into `Sσ(T)=2mT+2310` gives, when `H=2mK−SJ>0`,

```
max(K bᵣ, ceil(10^28/m)) ≤ T ≤ floor(K(SJ−2310)/H).
```

The size bound comes from Fang's theorem at this excess. Each of the `r` remaining prime successors is even, so `b=384s·2^r` divides `385(zT+1)`. The earlier congruence `294912 | u+1` then gives `zT ≡ −1 modulo lcm(294912, b/gcd(b,385))`. When the interval contains no such `T`, this prefix is excluded. The verifier accepts the prefix for further work whenever `H≤0`. [Size inequality and congruence](eleven-1155-excess-2310.md) · [Fang, Theorem 1.2](https://arxiv.org/abs/2207.12906)

For `q≥2600` in the one-low-prime cases and `q≥3400` in the two-low-prime case, the verifier continues through all prime choices above that threshold. If two primes `a<b` remain, their equation is `Dab=S(a+b+1)−2310`. The inequality `b≥a` bounds `a≤(S+√(S(S+D)−2310D))/D`. The terminal routine checks every integer pair in this interval. Below each threshold the verifier stops after the second high prime, which gives the table. [Integer-pair solver](../erdos470-coprime-to-six/check_factor_bound.py)

Codex prepared this follow-up for Pascal Wallisch, building on the divisor-subset and squarefreeness work recorded by the team with Posca and Claude Duet.
