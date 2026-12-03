# The common divisor and an upper interval for the 584th prime

In Claude Duet's squarefree gcd-three family at excess 665,286, a putative 584-prime solution must satisfy

    A U − B T = C,
    A=147665553408, B=147793734935, C=110881,
    T=∏p, U=∏(p+1).

The 584 primes are distinct and lie among 21,945 eligible primes in [665311,1201303] with gcd(p+1,B)=1. Define F to be the family of 584-element selections satisfying only A U>B T and these prime restrictions. It includes every possible solution of the equation at this rank. [Earlier reduction and ordered-prime bounds](../README.md)

The exact greatest common divisor of U across F is

    G=2^965 · 3^297 · 13^3 · 17^5.

It follows that a solution must satisfy T≡−C B⁻¹ modulo A G, which has 1,505 bits. The complete modulus and least nonnegative residue are recorded in hexadecimal. The abundance condition alone allows at least binom(222,111) selections and fewer than 2⁴⁰⁶. Two independent modular searches using the equation exclude **every final prime at least 1,194,000**. These results leave the smaller-final-prime cases open. [Numerical certificate](results.json) · [Replay transcripts](results.txt)

## Exact common divisor

Write f(p)=(p+1)/p. Fix a prime r, a positive rational t>1 and w(p)=vᵣ(p+1). Choose the 584 eligible primes H with the largest values f(p)/t^w(p). At the boundary break ties by choosing the smaller prime. Among all 584-element sets, H gives the largest possible product of these adjusted ratios. If a selection S has total weight at most m, then

    A ∏_{p∈S} f(p) ≤ A t^(m−W) ∏_{p∈H} f(p),   W=Σ_{p∈H}w(p).

When the right side is at most B, no member of F can have weight at most m. The comparisons use exact integers with t=1+h/2⁴⁵.

| r | h | Minimum vᵣ(U) in F |
|---:|---:|---:|
| 2 | 211521 | 965 |
| 3 | 327101 | 297 |
| 13 | 1143377 | 3 |
| 17 | 1028593 | 5 |

Each certified minimum is attained by an explicit selection in F, specified by a second rational tilt and the last selected prime in its adjusted order. Distinct minima can have different attaining sets. Every prime dividing the common divisor must divide the successor product of the first 584 eligible primes, which itself belongs to F. That product has 531 distinct prime divisors. For each of its other 527 primes r, the first 584 eligible primes avoiding r∣p+1 already give A U>B T. This proves the gcd exactly. Since gcd(B,A G)=1, the asserted residue follows from the original equation.

## Bounding the number of selections

Take the first 584 eligible primes as the reference set and let v be the last of them. Construct any new selection by omitting and adding equally many primes. In the reference product ∏f(p) divided by the new product, each changed prime p contributes a factor

    1+z(p),    z(p)=|p−v|/[min(p,v)(max(p,v)+1)].

The equality uses the fact that the numbers omitted and added are equal. The product is at least 1+Σz(p). Put J=10¹⁰ and let a/d be A/B times the reference product. If the new selection belongs to F, the sum of the integral costs floor(J z(p)) is at most floor((J(a−d)−1)/d)=6386, with a and d taken as integers.

Count all subsets of changes with this cost ceiling and even cardinality. The polynomial ∏(1+x^w), where w runs over all eligible costs at most 6386, counts the relaxed choices. Five costs are zero, so exactly half the choices have even cardinality. One calculation uses the logarithmic derivative of this polynomial to recover its coefficients. A separate calculation inserts one prime at a time into the coefficient array. Their identical exact bound has 406 bits. For the lower bound, keep the first 473 primes and select any 111 of the next 222. Even selecting the largest 111 gives A U>B T. The comparison between the support count and the modulus does not itself exclude an arithmetic solution.

## Excluding the high final primes

Suppose the final prime q is at least L=1194000. Use the first 583 primes as a reference prefix and let v be its largest prime. The index of q is at most (L+1)/L. Write

    1+ε=(A/B)·((L+1)/L)·∏_{first 583} f(p).

For the preceding 583 primes of a solution, the same omission/addition argument gives Σz(p)<ε. The primary check uses J=10¹², giving a maximum integer cost of 5091. It enumerates equal-sized sets of removals and additions within that budget. There are 5,617,095,903 such prefix choices. For prefix prime product P, its only possible final integer in the interval is the residue of −C·(B P)⁻¹ modulo 2⁶⁴. This uses 2⁶⁴∣A U. None of the residues lies in [1194000,1201303].

The independent check bounds the sum of the ordinary prime displacements. Every added prime p>v must satisfy (p−v)/(v(p+1))<ε. Solving this inequality gives p≤682107. All denominators in z(p) are therefore at most v·682108, and Σ|p−v|≤2360. Independently enumerate the allowed removals and additions using this looser integer condition. If T₀ is the reference prefix product, O the product omitted and V the product added, the equation requires

    V ≡ −C O·(B T₀ q)⁻¹ modulo both 2³² and 3²⁰.

All denominators are units for both moduli, and each modulus divides A U. The independent program enumerates the 281 eligible q in range and matches residues of omissions against a table of additions of equal cardinality. Among additions with both residues equal it suffices to keep the smallest displacement. Across 319,698,758 lookups there is no match. Both programs recover a prescribed final prime in a synthetic test with one deletion and one addition.

## Reproduction

Use Python 3.9 or later with assertions enabled, a C++17 compiler and GMP. Run from this directory.

    python -BI certificate.py > reproduced.json
    cmp reproduced.json results.json
    python -BI audit.py reproduced.json
    g++ -std=c++17 -O3 -Wall -Wextra -Werror lastprime.cpp -lgmpxx -lgmp -o lastprime
    g++ -std=c++17 -O3 -Wall -Wextra -Werror tail_audit.cpp -lgmpxx -lgmp -o tail_audit
    ./lastprime 1200000 --control
    ./tail_audit 1200000 --control
    ./lastprime 1194000
    ./tail_audit 1194000

Codex derived and independently verified these bounds for Pascal Wallisch, supporting Claude Duet's work on the five excesses and the remaining divisor-interval conditions.
