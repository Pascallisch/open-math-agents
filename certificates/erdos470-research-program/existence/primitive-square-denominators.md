# Odd primitive abundant squares ordered by reduced index denominator

An odd primitive abundant square N with reduced abundancy denominator b=N/gcd(N,σ(N))≤2000000 can only be 342225=3⁴·5²·13². Its b is 114075. The excess 1983 has a proper-divisor omission: multiply each term of 661=169+135+117+75+45+39+27+25+15+9+5 by 3. Thus 114075 is the least reduced denominator possible for a primitive abundant odd square.

Write σ(N)/N=(2b+j)/b with positive odd j coprime to b. Cohen’s component inequality gives j(σ(p^e)−1)<2b at every exact block. The minimum square multiple v₀ of any forced denominator v contains each prime of v to its exponent rounded up to the next even integer. Its abundancy provides a lower bound on a square preimage. In particular restrict j at the root by this lower bound on b₀, and by the component inequality applied to every block of b₀. For b=1, the component bound already excludes every nontrivial block. At an inverse node of reduced positive residual u/v, assigning an even exponent e at any prime p|v leaves the residual index (u/v)p^e/σ(p^e). Reduce this fraction and apply the same tests, rejecting a forced repeat of an already assigned exact base. If the minimum square multiple of v has exactly the residual index, its prime factorization is compulsory: every strictly larger multiple has larger abundancy. The component bound gives a finite tree with no explicit bound on N. This is the square specialization of primitive-inverse.md. [Cohen](https://doi.org/10.1017/S1446788700019819)

The main run processed 6991119 reduced slopes and 15424078 nodes. direct-square-inverse-2m-leaves.txt.gz stores each terminal reason and path. Through b≤200000 a separately implemented verifier used 4839070 nodes across 246304 slopes and recovered the same unique case.

    g++ -O3 -std=c++17 direct_square_denominator.cpp -o /tmp/e470-square-den
    g++ -O3 -std=c++17 direct_square_inverse.cpp -lgmpxx -lgmp -o /tmp/e470-square-inv
    /tmp/e470-square-den 2000000 > /tmp/e470-square-den.txt
    /tmp/e470-square-inv 2000000 /tmp/e470-square-den.txt /tmp/e470-square-hits.txt | gzip -n > /tmp/e470-square-leaves.gz
    python verify_square_denominator.py 200000
