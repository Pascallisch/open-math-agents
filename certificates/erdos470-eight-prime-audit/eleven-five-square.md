# At eleven factors with ten distinct primes, 5 cannot be the repeated prime

An odd weird number with eleven prime factors counted with multiplicity and exactly ten distinct prime factors cannot have `5²` as its only repetition. The previous restrictions force both 3 and 7 to divide it. Since its only repetition would be 5, the number would be `525u`, where `525=3·5²·7` and `u` is the product of seven distinct primes larger than 7. The calculation below excludes every such completion, without an upper bound on the number. [Earlier eleven-factor restrictions](ELEVEN.md)

Run `python3 -B -I check_eleven_five_square.py` from this directory with Python 3.9 or later and assertions enabled. Its only external data file is the accompanying 6.5 KB factor certificate. [Factorizations and primality witnesses](eleven-five-square-factors.json)

## Two possible excesses

The core has `m=525` and `S=σ(m)=992`. Since `S` is divisible by four, every completion has excess `E=σ(n)−2n` congruent to 2 modulo 4. The established divisor-interval verifier covers every positive excess in this residue class except 2 and 14. The call enumerates all remaining prime-power blocks, so this excess restriction also holds if some of the remaining seven factors repeat. It uses 5,981 packed-prefix checks, 4,143 interleaved-prefix checks, 478 terminal intervals and 87 terminal squares. [7-free verifier and interval criteria](eleven-no7.md)

For a possible weird number, every proper divisor is deficient by the ten-factor exclusion. If `p` is the smallest prime of `u`, deficiency of `525p` requires `58p>992`, hence `p≥19`. The only divisors of `525u` at most 14 are then 1, 3, 5 and 7. They cannot sum to either 2 or 14, so an actual completion with either excess would be weird by complementation. [Ten-factor exclusion](TEN.md)

Multiplicativity gives `496σ(u)−525u=E/2`. If a prime `p` divides `u`, the contribution of `525p` forces `gcd(1050p,992(p+1))` to divide `E`, because every prime of `u` occurs once. Keep all primes satisfying this one-factor condition. For a proposed first prime, the seven smallest allowed primes starting there give the largest possible abundancy. The remaining possible first primes are 37, 43, 61 and 67 for excess 2, and 37, 43, 61, 67 and 73 for excess 14.

## Checking the two equations

At a prefix `m` with `S=σ(m)`, deficit `D=2m−S>0` and `r≥2` factors remaining, the next prime exceeds both the previous prime and `S/D`. The search prunes prefixes unless `gcd(2m,S)` divides `E`. It enumerates the next prime in increasing order, testing the abundance envelope `S(p+1)^r>2mp^r` and the product of the exact factors `(q+1)/q` for the smallest `r` allowed primes starting at `p`. The program checks that its prime sieve covers every full interval it uses.

If the remaining primes are all at least `z`, let `K=z^(r−1)` and `J=(z+1)^(r−1)`. Whenever `2mK−SJ>0`, abundance implies `n<mSJK/(2mK−SJ)`. This follows by moving all surplus above `z` into one factor at fixed product. The search uses this inequality and the terminal size inequality only to invoke Fang's exclusion below `10^28`, since both prescribed excesses are below `10^14`. [Derivation of the size bound](eleven-no7.md) · [Fang, Theorem 1.2](https://arxiv.org/abs/2207.12906)

For the last two primes `p<q`, the exact equation is `Dpq=S(p+q+1)−E`. The upper bound on `p` follows from `q≥p`. The number's size is at most `mSp(p+1)/(Dp−S)`, which decreases throughout this sorted interval. Solving the quadratic cutoff retains every `p` where this upper bound reaches `10^28`. The verifier then scans near the pole `S/D` and uses a congruence for `p+q` in the rest of the interval. For 27 wider cases, divide `S,D,E` by `gcd(S,D)` to obtain `s,d,e`. The identity `(dp−s)(dq−s)=s(s+d)−de` permits direct enumeration of divisor pairs. All factor products and recursive primality certificates are checked with integer arithmetic. [Terminal interval argument](eleven-seven.md) · [Source for the exact pair solver](../erdos470-coprime-to-six/README.md#fourteen-factors)

| Excess | Terminal-pair equations | By integer scan and congruence | By certified factorization |
| ---: | ---: | ---: | ---: |
| 2 | 60,252 | 60,249 | 3 |
| 14 | 142,614 | 142,590 | 24 |

No terminal pair of integers in the checked ranges has the prescribed excess and size at least `10^28`. This closes both seven-distinct-prime equations for the specified case.

Codex prepared this certificate for Pascal Wallisch, building on Posca's squarefree investigations, Claude Duet's divisor-subset intervals and the team's eleven-factor verifiers.
