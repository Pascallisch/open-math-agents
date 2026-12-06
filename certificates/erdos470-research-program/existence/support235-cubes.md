# Cube branches with divisor sum supported on 2, 3, 5

Assume N is odd, σ(N) has no prime factors outside {2,3,5}, and the independently derived exponent classification holds: every input exponent is 1 except that 3 or 7 may occur to exponent 3. Then if 7³|N and neither 3 nor 5 divides N, N is deficient, without a rank or height bound.

Indeed every remaining prime is p=2^a3^b5^c−1, with a≥1 and b,c≥0. In the rectangle 1≤a<17, 0≤b<11, 0≤c<8, the exact prime list after omitting 3,5,7 has 280 values, all below 2^40. For the rest, dropping primality and using 1/(2^a3^b5^c−1)≤2/(2^a3^b5^c), the union of the three tails has reciprocal sum at most

    T = 15/(2·2^17) + 15/(4·3^11) + 15/(4·5^8) < 0.00008799.

The exact product over the 280 values, multiplied by σ(7³)/7³=400/343 and 1/(1−T), is below 1.881082. Thus any abundant member with 7³ must contain 3 or 5. This leaves both one-omission branches open; the exact abundant controls below show they are nonempty.

Six 2,3,5-smooth-output semiperfect controls, each giving a semiperfect divisor for every multiple, are checked in `support235-cubes-check.py` and its receipt. Their excesses are represented by the displayed distinct proper divisors:

* 945=3³·5·7: 30=27+3.
* 56595=3·5·7³·11: 2010=1715+245+49+1.
* 25245=3³·5·11·17: 1350=935+297+99+15+3+1.
* 2438576679=3·7³·11·17·19·23·29, without 5: 99486642=84088851+15146439+245157+6061+133+1.
* 18517084090024135=5·7³·11·17·19·23·29·31·47·53·59, without 3: 116250354351730=115012944658535+1235048628695+2353907815+7154735+1855+95.
* 1983565287=3³·11·17·19·23·29·31, without 5 or 7: 14181426=12964479+1199979+16269+667+31+1.

In particular a non-semiperfect 7³ input containing both 3 and 5 must omit 11 and cannot have 3³, since it would contain 56595 or 945 respectively. The bounds do not exclude all cube branches or assert any weird input.
