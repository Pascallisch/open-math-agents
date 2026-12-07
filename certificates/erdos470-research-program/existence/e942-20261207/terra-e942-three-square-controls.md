# Three fresh square blocks: actual positive and negative controls

Internal existence-lead construction, 2026-12-07; no exact E942 solution, inaccessible actual excess, semiperfection, or Dot approval is claimed. This uses the previously certified trap prefix and does not rerun Posca's fixed-resultant factor work or Duet's searches. The accompanying self-contained replay proves all displayed added primes by Pocklington with witness 2, and proves its Pocklington prime factors and the old small prime bases by trial division.

For a fully factored deficient H with A=104 sigma(H) and d=105H−A>0, adjoining a fresh singleton s gives the **actual** residual

    F=104 sigma(Hs)−105Hs−157=A−d s−157.

Thus any verified fresh prime s <= floor((A−158)/d) gives F>0, while one sufficiently above (A−157)/d gives F<0. Every new block must first be multiplied into both H and its real divisor sum; the displayed bound does not itself prove a suitable prime or gcd conditions.

Start with the physical trap prefix

    H0=317⁴·631·1423·1447·1453·1471·1531·1543·1319²·163417·17751121.

Append three fresh square blocks at

    p1=10000000000000079,
    p2=100000000000000019,
    p3=1000000000000000079.

For each, the replay includes the true output p_i²+p_i+1 and checks the running prefix remains deficient and passes gcd(H,sigma(H))=gcd(sigma(H),105·157)=1. The resulting rank-14 prefix has

    d=97597942665686851590788143208709739827415865072943154138757490101804316783993769524237468335873602571669303977301267922703914329254581335201,
    floor((A−158)/d)=359683477262841.

Its full factored input and exact sigma are printed in the replay output. The separate fresh prime terminals s+=359683477262617 and s−=359683477262947 each preserve both gcd filters. The first yields actual F>0 and E(315Hs+)=942+6F>942; the second yields actual F<0 and E(315Hs−)<0. Both Q have rank 15, with three new repeated blocks and a fresh singleton beyond H0. Their complete integer inputs, true sigma outputs, residuals and actual excesses are in the .out file. This exceeds the scope of several fixed low-rank lanes but does not evade the general moving-rank restrictions.

The Pocklington certificates use witness 2 and the following certified factors of n−1, whose product exceeds sqrt(n):

    p1: 955193, 15814333;
    p2: 22237301, 2248474309;
    p3: 20658596041813;
    s+: 2081, 2440439;
    s−: 4027, 6589787.

All listed factors are proven prime by trial division in the replay. No probability-based primality claim is used.

Finally, the rank-14 prefix cannot be completed exactly by one fresh prime power of any positive height. With q0=floor(A/d)+1=359683477262842 and w=A mod d, the replay verifies w>157, d−w>0, 4d₂(q0)<−157q0² and d₂(q0+1)>0 for d_e(q)=d q^e−A sum_{j<e}q^j. The all-height normalized-index argument from terra-e942-terminal-all-heights.md therefore excludes d_e(q)=−157 for every integer q>=2 and e>=1. In particular the exact singleton divisibility remainder is also nonzero. This is a boundary check on this one prefix, not a conclusion about additional blocks or the actual excess's representability.
