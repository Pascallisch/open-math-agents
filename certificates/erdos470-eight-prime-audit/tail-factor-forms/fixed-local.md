# Complete fixed-modulus sieve with three free tail primes

Fix admissible primes x<y in the M=815,634,435 core family, and fix one of the nine candidate excess formulas. Write B=2Mxy, C=σ(M)(x+1)(y+1), g=gcd(B,C). The equation for the remaining three prime coordinates is

    C(z+1)(t+1)(w+1) − Bztw = E.

If z,t,w are free unit residue classes, this equation is solvable modulo **every** fixed modulus if and only if g divides E and gcd(E/g,C/g)=1. This result addresses congruences alone. Primality, the required ordering and simultaneous size bounds can add restrictions.

For necessity, take any prime ℓ. After removing ℓ to the smaller valuation of B and C, an integral solution needs the same divisibility in E. If the reduced C still contains ℓ, then the reduced B is a unit and E after division must be a unit too. For the actual prime tails this unit requirement always applies at primes dividing C: its prime factors divide σ(M), x+1, or y+1 and are all smaller than z. Here the largest prime factor of σ(M) is 137.

For sufficiency it is enough to solve each prime-power modulus independently and apply the Chinese remainder theorem. Write b,c,e for the coefficients after extracting their common ℓ-power from B and C. At least one of b and c is a unit. If b and e are units, choose z=−1 and t=1; then w=e/b is a unit modulo every desired power. This also covers the only case needed at 2 and 3: B has valuation one and C has larger valuation there, so the required condition is exactly v₂(E)=v₃(E)=1.

Suppose ℓ≥5. In the multiplicative group of the field with ℓ elements, every unit is a product of three units each different from 1. In fact any prescribed unit splits as a product of two such units by choosing the first outside {1,target}; one may also prescribe any third factor other than 1. If b,c are units and e vanishes modulo ℓ, choose nonzero z,t,w so that the three factors 1+1/z, 1+1/t, 1+1/w have product b/c. Each chosen factor differs from 0 and 1. Then c(z+1)(t+1)(w+1)−bztw=0 modulo ℓ. The coefficient of w equals −bzt/(w+1) at that solution and is nonzero modulo ℓ. Fixing z,t allows the linear equation to lift w uniquely to arbitrary powers.

Finally if b vanishes modulo ℓ then c is a unit. For nonzero e factor e/c into three units different from 1 and assign them to z+1,t+1,w+1. For zero e choose z=t=1 and w=−1. In both cases the w coefficient modulo ℓ is c(z+1)(t+1), a unit, so all needed higher powers again lift. If the target modulus is contained in the extracted common factor, the original congruence is automatic.

A segmented trial-prime sieve over the entire interval M−4≤x≤1,359,390,724 counted the table below. It tested all six y=x+d prime conditions, E=M+x+j≥1,631,269,518, E mod 36 in {6,30}, and both conditions from the criterion. These are counts of prime pairs with assigned excess, before any constraints on the three actual primes beyond local arithmetic. Some prime pairs occur with multiple candidate excesses.

| d | j | Prime pairs | Lower bound and E mod 36 | All local conditions | First surviving x |
|---:|---:|---:|---:|---:|---:|
| 4 | −4 | 1,658,563 | 552,066 | 201,944 | 815,638,279 |
| 2 | −2 | 1,660,250 | 553,754 | 135,907 | 815,636,201 |
| 6 | −2 | 3,319,915 | 553,147 | 198,432 | 815,637,461 |
| 6 | 2 | 3,319,915 | 553,204 | 271,568 | 815,639,893 |
| 10 | 2 | 2,214,526 | 736,778 | 254,182 | 815,635,081 |
| 4 | 2 | 1,658,563 | 552,990 | 149,294 | 815,637,817 |

The total is 1,211,327 (x,y,E) triples. Each of the three wider forms E=M+x+y+k also has prime pairs satisfying the full local criterion. Examples (k,x,y,E) are (−5,815634601,815634667,2446903698), (−3,815634553,815634593,2446903578), and (−1,815634563,815634593,2446903590). All escape the core translates by 0,x,y,x+y; none gives the remaining three primes.

```sh
c++ -O3 -Wall -Wextra -Werror -std=c++17 local_primes.cpp -o /tmp/erdos-local-primes
/tmp/erdos-local-primes
python3 -IB local_controls.py
```

`local_controls.py` compares direct unit-triple enumeration against the valuation criterion for all normalized coefficient classes at moduli 5,7,11,13,25,49 and all relevant classes at 16,27. It also verifies the wider prime-pair examples by trial division and checks the divisor-sum translations explicitly. Codex independently derived the local criterion, using the witness lane's nine-form reduction.
