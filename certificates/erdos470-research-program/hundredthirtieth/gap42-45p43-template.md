# A distinct E=42 family and an exact mixed-tail obstruction

Let r>42 be prime and W=45r. If r≡1 mod3 and r≠−1 mod5, then gcd(2W,σ(W))=6. The proper-divisor sums of W miss 42: every divisor at most 42 comes from 45, and those proper divisors 1,3,5,9,15 sum to only 33. Hence a unitary extension N=WU with every fresh base >42 and actual excess 42 would be weird. The exact equation is

    13(r+1)σ(U)−15rU=7.                                    (1)

If 7 divides r+1, reduction mod7 forces 7|U, contrary to roughness. More generally, if an odd prime ℓ>7 divides r+1, then (1) gives U≡7/15 modℓ. If (105/ℓ)=−1, that excludes square U at every rank. This covers, for example, every prime r≡43 mod15015: r+1 is divisible by 11 and (105/11)=−1. Dirichlet's theorem supplies infinitely many primes in that reduced progression; no corresponding exact U is asserted.

## Concrete seed r=43

W=1935 has σ(W)=3432 and actual deficiency 438. Equation (1) becomes

    572σ(U)−645U=7.                                        (2)

Modulo 11, U≡−1, a nonsquare. Thus square tails are impossible. Exact saturation of the seven smallest fresh primes 47,53,59,61,67,71,73 remains below 645/572, so at least eight distinct bases are necessary. Moreover σ(U)≡2 mod3; it is coprime to 3,5,7,43. For squarefree U, each base is 1 mod3 and avoids −1 mod5,7,43; the number of bases is odd. Even the first 17 eligible singleton factors have index below 645/572, so squarefree U needs at least 19 bases.

If exactly eight bases have only exponents 1 or 2, mod3 requires an odd number of singleton blocks. The smallest admissible singleton bases begin

    61,67,73,103,127,151,157,

and the smallest admissible square bases begin

    47,59,71,83,89,101,113.

Exact product upper bounds exclude singleton counts 1,5,7. Count 3 could cross only on the cheapest support, but that support contains 61 and 47², and 61|σ(47²)=2257. This is impossible because 61 divides N but not the target excess 42. Omitting either 61 or 47² gives an index upper bound below the target. Therefore the whole eight-base {1,2}-exponent template is excluded, without a support census. Other exponents and larger ranks remain open.

## Exact terminal inverse and a real near-deficient prefix

For any fixed U, put D=15U−13σ(U). If D>0, the only possible core prime in (1) is

    r=(15U−7)/D−1.

Necessary cheap screens include D|(15U−7), gcd(D,3·5·7·13)=1, r prime and fresh, and r>42. The divisibility and gcd restrictions follow by reducing the exact equation, not by numerical approximation.

For the concrete core r=43, take the actual unitary prefix

    V=61·73·(59·71·83·89·101·113·131·167)².

It has σ(V) coprime to 3·5·7·43, gcd(V,σ(V))=1 and σ(V)≡1 mod3, so an extra singleton 1 mod3 has the correct mod-3 contribution. The true prefix W V is deficient by

    3132956332777714575558745716120253974.

But D=15V−13σ(V)>0 gives a nonintegral inverse whose floor is 37, below the required >42. Therefore this prefix cannot be completed by the selected final singleton. This is a real near-deficient control, not a formal normalized core or witness.

`gap42_45p43_template.py` verifies the low hole, all rational bounds and factor assertions, and the exact arithmetic for this prefix. The inverse and saturation methods are existing project tools; the structured family and targeted checks are not a global rank exclusion.
