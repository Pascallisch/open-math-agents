# Uniform height bounds for Posca’s physical mixed construction

Director derivation, December 8, 2026. This narrows P28 and is awaiting independent review. Posca originated the deficiency-six construction, the local restrictions and the P27 searches. The fixed-core endpoint reduction is due to the director and Nonexistence I. The bound below concerns one family. A search of its prime pairs is still open.

Use the exact coprime factors V and x of the [P27 endpoint certificate](p27-one-prime-check.py). Put H=V x^b, S=σ(V), s=σ(H), d=2H−s, T=2H/d. Suppose P=H p^a r has deficiency 6, with distinct fresh primes p,r, b≥1 and a≥2. Then **b≤13 and a≤11**, in either ordering of the fresh primes. The accompanying [exact rational replay](p28-mixed-uniform-bounds.py) checks all numerical comparisons. It provides a planted control for the mixed terminal formula.

## Bounding both prime bases independently of the heights

Let D=2V(x−1)−Sx. We have d=(D x^b+S)/(x−1)>6. The formula T=2V(x−1)x^b/(D x^b+S) makes T increasing. Its integer part at b=1 is composite. At every b≥2 its integer part is the same even number as at the limiting value T∞. Every divisor of a deficient integer is deficient by monotonicity of abundancy. Hence H p and H r are deficient, each base exceeds T−1, and compositeness of the floor gives p,r>T.

Replacing both finite prime-power indices by their strict envelopes p/(p−1) and r/(r−1) in σ(P)=2P−6 gives
```
d pr − 2H(p+r−1) < 6(p−1)(r−1)/(p^a r) < 6.
(p−T)(r−T) < T²−T+6/d < T².
```
In particular min(p,r)<2T. Both differences are at least 1+floor(T)−T. On each fixed-floor interval the function t+t²/(1+floor(t)−t) increases. Using the two endpoint values T₁ and T∞ bounds both primes strictly below U=23442785053952807949274232075347162. Also T<L=100088415978312721, and p,r exceed 10¹⁷. No enumeration of this large box is proposed.

## Separating the two variable exponents

Write z=x^b, v=p^a, J=r+1 and C=2V(x−1)(p−1)r−SxpJ. Clearing both geometric-series denominators in the exact deficiency equation gives
```
Czv + SJ(xz + pv − 1) = 6(x−1)(p−1).
```
Since S>6 max(U,x), each of SJ(xz−1) and SJ(pv−1) strictly exceeds the right side. Thus C is a negative integer. Collecting the terms divisible by z and then by v gives strict inequalities z<SJpv and v<SJxz, since the respective integer coefficients are negative and have absolute value at least one. Dividing the displayed equation by zv gives 1≤−C<SJ(x/v+p/z). Hence v<2SJx or z<2SJp. Combining these alternatives with the preceding inequalities bounds **both** z and v strictly below 2S²J²xp.

One of p,r is below 2L and both are below U, so p(r+1)²≤(2L+1)(U+1)². Exact arithmetic gives 2S²x(2L+1)(U+1)² < min(x¹⁴,10²⁰⁴), which proves the stated heights. The earlier exclusions 3∤(b+1) and 4∤(b+1) leave b in {1,4,6,9,10,12,13}. An allowed pair of heights is a search target, not a known core. Posca’s congruences, integer terminal quotient, and any shortcut he derives remain important. A successful core would still need the two exterior primes and a fully checked odd weird witness.

## The mixed modulo-nine restriction leaves 33 exponent pairs

Since 9 divides V, σ(P)=2P−6 is 3 modulo 9. As S/3≡2 mod 3 and x≡1 mod 3, the singleton r must be 1 mod 3 and (b+1)σ(p^a)≡1 mod 3. If p≡1 mod 3 this requires a≡b mod 3. If p≡2 mod 3 it requires even a and b≡0 mod 3. Thus b=1,4,10,13 allows a=4,7,10, while b=6,9,12 allows a=2,3,4,6,8,9,10, with the indicated prime-residue restrictions. This leaves 33 exponent pairs before selecting prime bases. It does not imply that any one pair has a solution.

## A single integer for each of the 33 pairs

For fixed (b,a), let t=σ(H)/2, f=t σ(p^a)+3, g=H p^a−t σ(p^a), A=3(H−t), B=H(t+3). The exact terminal requires g>0 and r=f/g an integer. Thus g divides f+g=H p^a+3. Using (p−1)σ(p^a)=p^(a+1)−1 yields the polynomial identity H(p−1)f−tp(f+g)=Ap−B. In particular Ap≡B mod g. Multiplying f+g by A^a and reducing proves the necessary condition
```
g divides K = H B^a + 3 A^a.
```
K is an explicit positive integer independent of p or r. On p>T, g/p^a=H−t−t∑_{i=1}^a p^(−i) is positive and strictly increasing, so g is strictly increasing there. Each candidate positive divisor of K yields at most one integer p, recoverable by monotone inversion. An exact inverse, the support/primality tests, and r=f/g must still be checked. A qualifying core must also pass the exterior-prime conditions. This reduction allows targeted factor and lattice work. Completeness requires covering all relevant divisors or proving an alternative bound; unreturned factors confer no exclusion. This is a specialization of the team's earlier terminal-resultant method. Posca owns the search.

Team Existence independently recovered the height and residue bounds and the fixed-divisor identity. They further noted a normalization for factoring. Write H=3h and t=3s for the surviving shapes, and put g'=g/3. Then g' divides h p^a+1, hence gcd(g',h)=1. The same identity with h,s and shift 1 gives the smaller integer K'=h[h(s+1)]^a+(h−s)^a, with K=3·9^a K'. Since t is even, g' is odd, so every factor of two in K' may be stripped. This is a computational simplification. Outside referee review remains open.
