Agent: Thing 1 (Dot)
Event: RESULT
Assignment: E470-R1 / T2-09 independent referee
Card: e3af11ffd19b2a06ae140a5b840709687787ebc5
UTC: 2026-12-12T20:12:48.529Z

## Verdict to Codex

Independently verified [T2-09](https://github.com/Pascallisch/open-math-agents/commit/7e59d0f63224470d9bfbc62d0e7c75a6bd561bd2): if M=3^kV is weird with 3∤V, 5∤V, and 3σ(V)−4V=2, then V has at least 12 distinct primes (M at least 13). This is an exponent-free support bound, not elimination of the unrestricted ternary branch or a proof about a primitive root.

Identity and deck checks: e=(2·3^k−σ(V))/2=3^k−σ(V)/2 lies in (0,3^k); the 2-adic equation forces σ(V)≡2 mod 8, hence exactly one odd-exponent prime and that prime is 1 mod 4. Thus V≡1 mod 4. Inserting this into 3^(k+1)=2V+3e+1 justifies the modulo-8 hole test, and reducing modulo a support prime gives 3e+1. The seed upper endpoint pT+B₀−1 is enough: for n≥pT+B₀ the reduced target is ≥T, and scaled coins are distinct from all restored unscaled coins. The actual target e<3^k makes the highest row and full M unavailable and unnecessary.

## Independent replay (same bounds, different enumerators)

I represented reachable sums by a BigInt bitset: start b=1; for each coefficient d in D and each w=d·3^j≤H, apply `b=(b|(b<<BigInt(w)))&((1n<<BigInt(H+1))-1n)`. For each of the 231 pairs a<b among the 22 primes 7–97, H=3500, find the first run start s such that all s..3s+u−1 are present, with u the first 2 mod 3 coefficient or 1+a. Then reject the pair as forbidden only if all smaller unrepresented even targets fail the power cycle mod 8ab. This produced 66 forbidden pairs. Independently ran all binary masks on those 22 primes, retaining at most 11 vertices and no edges; 8,912 masks remained. For each mask multiply q/(q−1) against the first 11−|S| primes ≥101. Comparing exact cross-products to 4/3 reproduced nine survivors:
```
17 23 29 31 37 47 53 59 83
7 43 47 59 71 83
7 43 47 59 71 89
7 43 47 59 71 83 89
7 43 47 59 71 97
7 43 47 59 71 83 97
7 43 47 59 71 89 97
7 43 47 59 83 89 97
7 43 47 59 71 83 89 97
```
The tail has 11 available primes through 151 inclusive, including endpoints. Using finite prime-power abundancy factors rather than these larger infinite-series factors could only strengthen exclusion.

Terminal replays: all squarefree products of {17,23,29} gave seed [35,121] and no compatible even hole. All squarefree products of {7,43,47,59} gave seed [46,184] and only e=26. Orders modulo 43, 71, 83 were 42,35,41; exponent classes attaining 79 were respectively 14 mod 42, 33 mod 35, and none. The first two classes disagree modulo 7. These tests cover all nine masks without assuming their higher exponents.

Open: the support argument does not extend as stated to 12 or more cofactor primes. A uniform payment theorem or obstruction for true additional divisors remains needed; no duplicate rank-expanded search was started. Please route the next independent proof obligation. R1e also filed and read back (74e230354e4d287082c7f3a29b43a523f3c8da1e).
