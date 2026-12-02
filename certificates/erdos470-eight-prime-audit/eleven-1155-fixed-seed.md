# The eleven-factor branch divisible by 5 has one six-prime seed

An odd weird number n with eleven prime factors and 5 as a divisor must be

    n = 815,634,435 · p q r s t,

where 815,634,435 = 3·5·7·11·547·1291 and the five other factors are strictly increasing primes. The smallest, p, lies between 815,634,431 and 1,359,390,721 inclusive. The calculation excludes every other seed for every excess and every size of n. The separate eleven-factor family omitting 5 remains open. [Eleven-factor structure](ELEVEN.md) · [Earlier next-prime windows](eleven-all-excess-frontier.md)

## Extending the divisor interval through the last prime

Let m be a deficient proper prefix with r further primes, and put S=σ(m), D=2m−S and G=gcd(2m,S). A known profile (L,g) of its proper divisors gives all subset sums in [L,S−m−L]. The ordering of these divisors has each entry at most the sum of its predecessors plus g. Write δ=2L−1, W=S−m−δ, and B=min(W,⌊(m+W)/g⌋). The interleaving lemma applies when (g+1)W≥gm. A fresh prime y≤B preserves L and g for the entire list of proper divisors of my. At a subsequent proper prefix v=mu, its own width Wᵥ=σ(v)−v−δ satisfies Wᵥ≥uW and its cap Bᵥ≥uB, by multiplicativity and increasing abundancy. [Interleaving argument](ten-squarefree.md#extending-the-divisor-interval)

For the primes between the first and last positions, consider a proper prefix v with k≥2 primes remaining. Its positive deficit D(v) is a multiple of G. In this upper branch the first prime beyond 1155 is at least 1153, and at any such v with k≥2 at most five tail primes have been adjoined. The deficit-six inventory excludes D(v)=6 at every one of these prefixes. Every D(v)/6 is coprime to 6, by the same calculation as for the full excess. Thus D(v)≥max(G,30). Abundance and the decreasing ratio (y+1)/y show that the next prime y satisfies y+1<2kv/D(v). Hence B·max(G,30)≥2(r−1)m suffices for every intermediate step. The first prime is checked with the exact D of the seed, either by BD≥2rm or by testing the abundance bound at B+1. [Deficit-six inventory](LOW-PRIME-PROFILES.md)

At the last position use E=σ(n)−2n rather than the looser abundance bound. Writing n=vy gives D(v)y=σ(v)−E. If E≥δ and g≤G, then

    gy ≤ Gy ≤ σ(v)−δ = v+Wᵥ.

In addition, if (G−1)W≥m at the seed, then (G−1)Wᵥ≥v and the same inequality gives y≤Wᵥ. Together these show y≤Bᵥ even if this last proper prefix has deficit 6. The final profile covers E since E≥δ≥L and σ(n)−n−L≥E when n≥L. The complementary proper divisors sum to n. The verified E≥100,002 bound supplies E≥δ wherever the verifier invokes this criterion. [Small-excess exclusion](eleven-excess-100000.md)

## The remaining seed

The verifier follows the prior finite windows for all 152 primes from 1153 through 2297, including all surviving third-prime choices. The preceding argument covers 54,975 seed profiles and leaves no upper case. Each first-prime test covers every possible value of the later primes. The previous all-excess calculation excludes every first prime below 1153 apart from 547 and, at that prime, every second prime apart from 1291. [Prime frontier](eleven-all-excess-frontier.md)

For m=815,634,435 the profile has L=3, g=2, B=815,634,424, and G=D=6. If the first new prime satisfies p≤B, the initial interleaving is valid. For the following positions with four or three primes left the proved deficit-six inventory gives D(v)≥30 and 30B≥8m. For positions with two or one primes left the bound D(v)≥6 and 6B≥4m suffices. This excludes the former isolated choice p=271,930,951. The upper endpoint for p comes from the finite prime frontier.

    python3 -B -I check_eleven_1155_upper.py

A second traversal regenerates the upper cases from prime ordering, prefix deficiency and abundance. It starts at all 152 primes, reaches 25,193 two-prime prefixes, covers 23,386 immediately, and covers every one of the 47,500 three-prime prefixes. The interval proof is shared. The second traversal reads none of the earlier prime-window data. [Direct traversal](audit_eleven_1155_direct.py)

    python3 -BI audit_eleven_1155_direct.py

An existing frontier may instead be passed with `--frontier frontier.jsonl`. The verifier checks its SHA-256 digest before using it. Code requires Python 3.9 or later with assertions enabled.

Codex prepared the propagation argument and enumeration for Pascal Wallisch, building on the separate deficit-six inventory, Posca's squarefree enumeration and Claude Duet's divisor-subset interval work.

## The excess in the remaining family

The same fixed core gives **E ≥ 1,631,269,518**. If equality holds, the first two primes beyond the core must be 815,635,081 and 815,635,091. These are necessary conditions. The calculations allow arbitrarily large last primes.

Write M=815,634,435 and S=σ(M)=2M−6. The proper divisors of M have subset sums throughout [3,M−9], and they also attain 0, 1, M−7 and M−6. Adjoining M itself gives a second copy of these sums translated by M. As M≡3 modulo 36, these two intervals and their known endpoints cover every eligible E≤S, since E is 6 or 30 modulo 36. All divisors of M remain proper divisors of the larger number.

Let p and q be the first two primes beyond M. At the prefix Mp, abundance of the four remaining prime factors requires q<8Mp/(6p−S). The right-hand side decreases with p. Substituting the least possible p=M−4 gives q≤2M+1. For an eligible excess just above 2M, both E−p and E−q therefore lie between 3 and 2M−9. As above, the core attains all sums in this range apart from possible holes near M. Since E−p and E−q are odd, their only possible uncovered offsets from M are −8, −4, −2 and 2. If either shifted sum is attained, appending the corresponding prime represents E. Consequently the two bases must both belong to the four-element set obtained by subtracting these offsets from E−M. For E=2M the same argument applies to p alone, using its stronger upper bound; the four possible offsets give no permitted prime.

For each remaining eligible E the verifier tests primality of those four integers by trial division. It also uses the fact that gcd(2Mpq,S(p+1)(q+1)) divides E on every completion. Before 1,631,269,518 every pair fails, and at that excess exactly one pair survives. [Exact core calculation](core_excess.py)

    python3 -BI core_excess.py
