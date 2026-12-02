# An upper bound on the excess in the exceptional five-prime tail

Let M = 815634435 = 3·5·7·11·547·1291, S = σ(M) = 2M−6 and T = S−M = M−6. Consider a primitive abundant number n = Mxyztw, where M−11 < x < y < z < t < w are primes. If n is weird, its excess E = σ(n)−2n satisfies

    E < 10y + 3x ≤ 20,390,860,582.

For specified x,y there are at most 234 candidate values. Each has the form bx+h for b = 0,1,3,4,…,24, or y+h or x+y+h, where

    h ∈ {2, M−8, M−5, M−4, M−3, M−2, M−1, M+2, 2M−8}.

This complements the earlier independent lower bound E ≥ 1,631,269,518 in this family. [Fixed-core lower bound](eleven-1155-fixed-seed.md)

## Core and prime bounds

Write P for the proper divisors of M, and A for the subset sums of *all* divisors of M, including M. An exact interval-union replay gives Σ(P) = {0,1} ∪ [3,T−3] ∪ {T−1,T}, and A = [0,S] except for the nine h above. The sorted entries of P have ordering gap at most 2. This means each entry exceeds the sum of all preceding entries by at most 2. Appending M raises the maximum to 6.

Abundance with five primes left requires x < 10M/6, thus x ≤ 1,359,390,724. The first three primes above M−11 are M−4, M+26 and M+62. The smallest four primes at least S−22 are 1631268851, 1631268871, 1631268901 and 1631268911. With x = M−4 and y,z,t,w set to those four, the resulting number is deficient. Since each abundancy multiplier (p+1)/p decreases with p, every candidate has y ≤ S−23 = 1,631,268,841.

## A central interval from two primes

The number x is smaller than S, so at most nine residues in [0,x−1] fail to belong to A. The four distinct divisors y,3y,5y,7y represent cy for ten coefficients c = 0,1,3,4,5,6,7,8,9,10. Their residues modulo x are distinct since x and y are different primes. Given any E, choose one such c for which a = (E−cy) mod x belongs to A, with 0 ≤ a < x. Set b = (E−cy−a)/x. If

    L = 10y+3x ≤ E ≤ U = (T−2)x−1,

then 3 ≤ b ≤ T−3. Therefore E = a+xb+yc is a sum of divisors from the disjoint lists D(M), xP and {y,3y,5y,7y}. Their total is V = S+xT+16y. By symmetry they represent [V−U,V−L] too. The checker verifies 2U+1 ≥ V at the corners of the rectangle of prime bounds, so the whole interval [L,V−L] is covered.

Order these initial divisors as P, M, x, y, the rest of xP, then 3y,5y,7y. Both x and y fit the preceding total. When xd belongs to the remainder of xP and d has predecessor sum H in P, its preceding total is S+y+xH. Thus the ordering gap at xd is at most 2x−S−y ≤ 0. The three small multiples of y also fit. This gives the central interval an ordering gap at most 6.

Let δ = 2L−1. An entry d extends a central interval [L,V−L] whenever d ≤ V−δ. Append the unused entries of yP in their original order. An entry yd with preceding unscaled sum H has at least S+xT+yH before it. Thus 2y ≤ S+xT−δ suffices. Next append Mx and My. Both fit since max(Mx,My) ≤ S+T(x+y)−δ. Finally append xyP. Its sufficient bound 2xy ≤ S(1+x+y)−δ also holds. Every cited scalar inequality is affine in each variable separately, so the four corners of the bounding rectangle suffice. This makes a complete proper-divisor profile for v = Mxy with margin L and gap at most 6.

## The last three primes

For a prefix u with this profile put Cᵤ = σ(u)−u−δ. Throughout the descendants of Mxy one has 7Cᵤ ≥ 6u. Indeed σ(u)/u ≥ S/M and δ/u is bounded above at the smallest allowable Mxy using the universal upper bound on δ. The verifier checks the resulting single integer inequality. The interleaving lemma permits the next prime up to min(Cᵤ,⌊(u+Cᵤ)/6⌋), which includes every integer at most u/4. [General interleaving lemma](ten-squarefree.md#the-subset-sum-certificates)

Abundance with k primes remaining implies the next prime is less than 2ku/D(u), where D(u) = 2u−σ(u). At Mxy and Mxyz the deficiency is at least 30. To check this, minimize each coordinate at the successive lowest primes and evaluate with exact integers. The slope of absolute deficiency in any one coordinate equals the deficiency after omitting that coordinate, positive by the same calculation at the shorter tuple. Thus z < 6v/30 and then t < 4vz/30. Both primes extend the profile.

Now u = Mxyzt has just w remaining and D(u) is a positive multiple of 6. If E ≥ L and E ≤ σ(u)−u−L, the profile already represents E. Otherwise E exceeds σ(u)−u−L = Cᵤ+L−1 ≥ 2L−1, where the last inequality uses 7Cᵤ ≥ 6u and u much larger than L. The identity E = σ(u)−w D(u) yields

    w ≤ (σ(u)−δ)/6 = (u+Cᵤ)/6 ≤ Cᵤ.

The same interleaving lemma now extends the profile through w. The final upper endpoint is σ(n)−n−L = E+n−L ≥ E. In either case the represented excess has a complement of proper divisors summing to n. Hence any weird example must have E < L.

## The 234 offsets

Each of the 26 translates of [0,S] with shifts 0,x,y,x+y,3x,4x,…,24x has at most nine holes. All shifts are represented using just xP and the singleton y. The initial shifts are increasing, because x < y < 2x, and consecutive shifts differ by at most S. The rest have spacing x < S. Also 24x ≥ 10y+3x throughout the range. Their union before removing holes therefore covers [0,L]. An excess escaping all 26 translates equals a shift plus one of the nine holes. The congruence E ≡ 6 or 30 modulo 36 can reduce this list further.

Run the dependency-free integer and interval audit with assertions enabled.

    python3 -IB outer_bridge.py

Codex prepared this certificate for Pascal Wallisch, building on the team's fixed-core restriction and interleaving theorem.
