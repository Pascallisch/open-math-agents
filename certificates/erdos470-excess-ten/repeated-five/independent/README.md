# Support-first check at excess ten

Let n=5ᵃm be odd with a≥2, m squarefree and gcd(m,15)=1. The two exact computations exclude σ(n)=2n+10 for every m with at most fourteen prime factors. The direct support search covers widths through thirteen, and the width-fourteen CRT proof is in [SHIFTED-CRT.md](SHIFTED-CRT.md). Both n and a are unrestricted in size. Such an n would be weird: its proper divisors sum to n+10, and the two distinct odd partitions of 10 are 1+9 and 3+7. With 3 absent, a representation of n would have a complement summing to 10, which is impossible.

Put X=5ᵃ and write s=σ(m). The exact equation is

    X(5s−8m)=s+40.

In particular v₅(s+40)=a, since 5s−8m is a unit modulo 5. Also s≡10 (mod 25), so exactly one prime in the squarefree support is 4 mod 5 and its successor is divisible by 5 exactly once. The gcd of n with σ(n) is 5, implying gcd(m,s)=1. These statements justify rejecting prefix cross-divisibility or a running divisor sum divisible by 25.

For k≥3 one can also write s=8u and eliminate u. The exact identities X(5u−m)=u+5 and (5X−1)(5u−m)=m+25 give m≡−25 (mod 5X−1). The independent verifier does not require this further filter. More generally, an odd 3-free solution has n≡1 (mod 3): if n≡2, a prime 2 mod 3 must occur to an odd exponent, forcing 3 to divide σ(n), whereas 2n+10≡2 (mod 3). From (5X−1)s=8(n+5) and v₂(5ᵇ−1)=2+v₂(b) it follows that v₂(n+5)=v₂(s)−1+v₂(a+1). At k≥3 this first gives n≡3 (mod 4). Since X≡1 (mod 4), one of the distinct primes of m is 3 mod 4, raising v₂(s) to at least k+1. Thus n≡19 (mod 24), and n≡475 (mod 600) when a≥2.

## Bounds before fixing the power of five

At a squarefree prefix m let d=8m−5s and let r be the number of remaining primes. Equality d=0 is impossible because 5 does not divide m. The fixed prefix 5ᵃm must be deficient while any prime remains. Its divisor sum is at least 31; appending a coprime prime p to a nondeficient prefix v gives excess pE(v)+σ(v)>10, and further extensions increase the excess. Thus dX+s>0. If d<0 this bounds the still unknown X strictly by s/(−d).

When d>0, abundance of a completion requires the next prime p to satisfy 5s·(p/(p−1))ʳ>8m. Bernoulli's inequality gives p<8mr/d. For a final prime the sharper saturation bound is p<5s/d. The verifier also multiplies the r candidate Euler factors at the smallest possible distinct primes, allowing every future incompatibility. Once even this optimistic product gives limiting abundancy at most 2, all larger next primes fail. A complete squarefree support requires d<0; it then recovers X directly by dividing s+40 by −d and tests that X is a power of five at least 25. This order avoids guessing X over most of the tree.

If the last-prime interval is longer than 5,000 odd-coordinate units, the search switches to X≤s(pmax+1)+40. This follows because the positive integer 5s(p+1)−8mp is at least 1. For each such X the last prime satisfies the exact factor identity

    (dX+s)(5s−dp)=8ms+40d.

Both divisions must be exact and determine p uniquely. This same identity applies to the fixed-power branches entered on a saturated proper prefix.

## Two remaining primes at a fixed power

Set A=(5X−1)s, B=8Xm, D=B−A>0. The next prime must exceed A/D whenever another prime follows, because the new prefix stays deficient. With two primes p<q the target is

    Dpq=A(p+q+1)−40.

If p₀ is the smallest permissible odd next coordinate, then q≤floor((A(p₀+1)−40)/(Dp₀−A)). Indeed q(p) decreases for p>A/D because AB−40D>0. Consequently T=p+q+1 lies in [2p₀+3, 2qmax+1] and satisfies AT≡40 (mod D). For each T the product (AT−40)/D and the discriminant (T−1)²−4pq recover both primes or exclude them. The implementation chooses between this progression and scanning the next prime, both exact. Every observed potential solution is printed and causes the negative certificate to fail.

## Required small primes and the modulus nine

Let k be the number of primes of m. Every solution with k≤19 has 11|m. Through k≤14 it also has 7|m and 17|m. Since each p|m must be coprime to σ(5ᵃ)=(5ᵃ⁺¹−1)/4, and 5 has multiplicative order 5, 6 and 16 modulo 11, 7 and 17, respectively, this gives the following restrictions.

| Cofactor width | Excluded values of a |
|---|---|
| k≤19 | a≡4 (mod 5) |
| k≤14 | Also a≡5 (mod 6) and a≡15 (mod 16) |

To prove the forced-prime statements, omit one chosen prime from the support search and test the necessary condition 5σ(m)>8m. At a prefix v with divisor sum s, discard a new prime p if p|s, if gcd(v,p+1)>1, or if 25|s(p+1). Each failure persists in every extension, contradicting gcd(m,σ(m))=1 or v₅(σ(m))=1. The first enumeration uses the bound p<8vr/(8v−5s) from the previous section when r primes remain, and the largest possible continuation ratio from the smallest remaining allowed primes. The second enumeration walks the ordered pool of primes compatible with v and bounds each continuation by the product of the first r available ratios (p+1)/p. This window may optimistically include future conflicts. Shifting the window to higher primes decreases every ratio. Appending any admissible prime increases the ratio, so an upper bound with r remaining also applies to any smaller support. Both algorithms immediately retain an already-surplus prefix, regardless of further restrictions. The two computations for k≤19 with 11 omitted terminate at 213 and 17 visited prefixes. Each asserted threshold has an explicitly checked compatible surplus support one step later. Those supports test the numerical gate; only the exact divisor-sum equation would supply an example.

There is also a modulus-nine restriction with no bound on k or a. Write r for the number of primes of m congruent to 2 mod 3. We have n≡1 (mod 3), so r and a have the same parity. If a is odd, both σ(5ᵃ) and σ(m) are multiples of 3 because r≥1. If a is even and r=0, both factors are units modulo 3, contradicting 3|σ(n)=2(n+5). Thus even a implies r≥2, again giving 9|σ(n). Consequently n≡4 (mod 9) in all cases. For k≥3 the earlier valuation bound v₂(σ(m))≥k+1 also gives n≡−5 (mod 9·2ᵏ).

Run `python3 -IB required_primes.py` for both omission proofs and the three positive limiting-abundancy controls. The transcript is `required-primes.txt`. `RepeatedFive.lean` proves the reduced divisor-sum equation, shifted-cofactor divisibility, final-prime factor identity and final-pair sum identity in the Lean standard library. The arithmetic file compiled with Lean 4.33.1 with warnings treated as errors and passed the separate kernel executable. `formal-results.txt` gives the exact version and axioms.

```sh
lean -DwarningAsError=true -o RepeatedFive.olean RepeatedFive.lean
LEAN_PATH=. leanchecker RepeatedFive
```

## Infinite classes of exponents

If d divides a+1 and an odd prime p≥7 divides 5ᵈ−1, then p divides σ(5ᵃ). Since gcd(n,σ(n))=5, such a p cannot divide m. The table uses all such forbidden primes up to 257. In each row two finite searches found no compatible cofactor with fewer than the stated number of primes and limiting abundance 5σ(m)>8m. Thus an exact excess-ten solution in that exponent class must meet the listed lower bound.

| d dividing a+1 | Necessary minimum k |
|---:|---:|
| 5 | 21 |
| 6 | 17 |
| 12 | 33 |
| 15 | 25 |
| 30 | 42 |
| 36 | 39 |
| 60 | 113 |
| 120 | 119 |
| 180 | 133 |

For d≤36 the two methods are the finite next-prime bound and the ordered sliding-window bound above. For the three wider rows a separate breadth-first proof checks the sliding-window result. At each prefix its candidate next prime has the explicit bound p<8vr/(8v−5s). It bounds every possible suffix by taking the smallest eligible primes, skipping any choice whose successor would create a second factor of five. This greedy upper bound is exact for the relaxed suffix condition: from the available primes it retains in order all primes with 5∤p+1 and at most the earliest prime with 5|p+1. Each retained choice maximizes its individual ratio subject to that restriction. All higher choices yield a weakly smaller ratio. Shrinking the ordered pool as the first candidate advances cannot increase this upper bound. Pairwise conflicts among the future primes can only lower the achievable ratio further. In comparison the sliding-window method checks the five-adic condition on each prefix extension but allows future primes to conflict at five within its optimistic window.

The transcript contains independently checked compatible prime supports at each stated lower bound. Each exhibits limiting abundance for that relaxed search, which tests the threshold and supplies a positive control. For d=180, for example, 7,11,13,19,31,37,41,61,71 and 181 are forbidden, and even 132 cofactor primes cannot reach the required ratio while respecting the prefix restrictions. Run `python3 -IB exponent_progressions.py` with `required_primes.py` in the same directory. The complete output is `exponent-progressions.txt`.

## Results and controls

At ten prime factors just one admissible support has 5s>8m, namely (7,11,17,19,23,31,47,53,71,73). Here m=228,948,453,198,619 and s=366,550,796,206,080. The division for X has quotient 314 and remainder 315,187,591,448. At eleven factors the search visits 119 prefixes and 58 completed supports with 5s>8m. The only saturated proper prefix is the ten-prime tuple and allows X=25 or 125. At thirteen factors it visits 769,724 prefixes, including 740,897 completed supports with 5s>8m; the largest derived prime bound is 428,131,783. The long final ranges use the factor identity. No solution is found.

The real number 40 satisfies σ(40)=90 and tests the base identity with X=5, m=8. The positive arithmetic controls also construct 376 exact two-prime equations at powers X≥25, and recover the final prime by the factor identity in all 376. Their constructed prefix divisor-sum parameter is free; the tests exercise the arithmetic of the verifier.

```sh
python3 -IB controls.py
python3 -IB support.py 1 2 3 4 5 6 7 8 9 10 11 12 13
```

The two commands use only the Python standard library and require assertions enabled. `support-through-13.txt` and `controls.txt` contain the replay output. The case m=1 follows immediately from σ(5ᵃ)/5ᵃ<5/4. This independent Codex calculation checks the repeated-five squarefree-cofactor family proposed in the parent note.
