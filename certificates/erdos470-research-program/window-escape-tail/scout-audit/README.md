# Independent C2-B consequence checks

Let T be deficient, S=σ(T), r a fresh prime, a≥1, and n=Tr^a. Every proper-divisor subset sum of n reduces modulo r to a member of Y(T), the subset sums of all divisors of T, which lie in [0,S]. For r≥S+2, residue S+1 is missing, and the longest possible represented interval has length at most S+1. In particular, if W(F) means every integer in [F+1,s(n)−F−1] is represented, then, when the interval is nonempty, s(n)−2F−1≤S+1, giving 2F≥s(n)−S−2. The same inequality is trivial when the interval is empty. For fixed T and F this fails eventually as r grows.

More sharply, when T is odd and T>1, Y(T) misses 2 (the only divisor below 3 is 1) and its complementary value S−2. Their residue classes remain missing for r≥S−1. The lengths of the longest runs allowed by these holes and the other residues outside [0,S] are bounded by:

| Condition on r | Maximum allowed run length L |
|---|---:|
| r≥S+2 | max(2,S−5) |
| r=S+1 | max(4,S−5) |
| r=S | max(3,S−5) |
| r=S−1 | max(2,S−5) |

Thus W(F) implies 2F≥s(n)−1−L. In the first case with S≥7 this becomes 2F≥s(n)−S+4. These are residue-only upper bounds; additional missing subset sums may strengthen them. The table is obtained by reading the runs between cyclic holes and was independently exhaustively checked for 4≤S≤100. Freshness and primality remain required for the n interpretation, though the residue calculation is purely arithmetic. Odd T=3, r=7 achieves the first bound and T=3, r=5 achieves the second; the original S+1 bound is sharp without oddness, e.g. T=2, r=5.

The director's further observation: for deficiency d=2T−S≥2, both floor(S/2) and ceil(S/2) are strictly between s(T)=S−T and T, hence absent from Y(T), and remain absent modulo r whenever r>ceil(S/2), because each class then has a unique representative in [0,S]. This central observation applies for arbitrary parity. At d=1 that strict gap argument fails.

## Independent count

Run `python -BI count.py` in this directory. This uses SymPy's independent prime generator and rational outward-rounded log bounds, rather than the original exact-product procedure. For p, put u=1/(2p−1); then 2u≤log(p/(p−1))≤2u+2u³/(3(1−u²)). Integer fixed-point outward rounding at 10^20 bounds the sum, and a rational ten-term atanh expansion with rigorous geometric remainder bounds log(2H/σ(H)). See count.txt for the printed margins.

For H=3·5·7·89·97=906465 and S=1693440, the first eligible prime is 393401. The saturated index is strictly below 2 for the first 43532 eligible primes and strictly above 2 after adding the 43533rd, 977269. This is the exact crossing of the saturated index: it establishes a necessary prime count for abundance under this ordering and that finite sufficiently large exponents can cross there. It does not assert weirdness, existence of a particular candidate, or validate other conditions of the escape construction.
