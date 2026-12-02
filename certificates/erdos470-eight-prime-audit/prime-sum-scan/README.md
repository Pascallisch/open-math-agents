# Fixed-modulus scan of the remaining prime-sum case

For the finite search below write M=815,634,435 and n=Mxyzwt with x<y<z<w<t. The hypothesis is E=M+x+y+k, with k∈{−5,−3,−1} and E<3x. The four possible third-prime positions are z=x+y+k−h with h∈{−8,−4,−2,2}. This verifier covers w,t>E. The earlier reductions supply x≤864,422,822, y≤917,238,237 and wt≤11,974,668,710,057,569,169. The upper bound on a=x+y+k is 1,729,262,352. The largest a at or below this bound with M+a≡6 or 30 mod 36 is 1,729,262,343. Therefore x+y≤1,729,262,348, and the implementation's slightly larger endpoint 1,729,262,352 is safe. [Outer alternatives](../OUTER-RESIDUAL.md) · [Prime-sum bounds](../PRIME-SUM.md)

Let S=σ(M)=2M−6 and put R=wt. Since the four factors (y+1),(z+1),(w+1),(t+1) are even,

    2Mx(yz)R ≡ −E (mod 16S(x+1)).

For fixed x let g=gcd(2Mx,16S(x+1)) and N=16S(x+1)/g. The primes y,z exceed every prime divisor of S and neither can divide x+1, as x+1<y. A completion therefore requires g|E, and yz is invertible modulo N. For all rows at this x the least residue is

    R₀ ≡ −(2Mx/g)⁻¹(E/g)(yz)⁻¹ (mod N).

The computation groups 256 rows and uses prefix products to obtain all inverses of yz from one extended Euclidean calculation. This argument applies to the even modulus N since every inverted number is a unit. The implementation uses exact unsigned arithmetic and checks that N<2⁶³ before using fixed-width quotients.

A candidate requires (E+1)(E+3)≤R. The code tightens the upper bound locally. At any lower endpoint y₀ for a group, consider z₀=x+y₀−7, w₀=M+x+y₀−4 and v₀=Mxy₀z₀. Actual y,z,w in this group are at least these endpoints. The ratio σ(Mxyz)/(Mxyz) is therefore at most A₀/v₀, where A₀ is S(x+1)(y₀+1)(z₀+1). When computing this bound the formal multiplicative expression is evaluated even if the endpoints are composite. Also (w+1)(t+1)≤(w₀+1)(R/w₀+1), since w₀≤w≤t. Abundance implies

    R(2v₀w₀−A₀(w₀+1)) ≤ A₀ w₀(w₀+1)−1.

Taking x=M−4, y₀=M+26, z₀=2M+15 and w₀=3M+18 gives the global bound R≤11,974,668,710,057,569,169. The scan uses its local bound when its denominator is positive. The maximum possible y at each x is also tightened by evaluating abundance with the minimal permissible z,w,t; this bound decreases monotonically as y increases.

To check each remaining lift R=R₀+jN, use the factors y+1 and z+1 of σ(n). Set d=z−x−y. At y≡−1 mod y+1 and y≡−x−d−1 mod z+1 the resulting necessary congruences are

    2Mx(x+d−1)R ≡ M+x+k−1        (mod y+1),
    2Mx(x+d+1)R ≡ −(M+k−d−1)     (mod z+1).

For long progressions of j the first congruence is solved as a linear congruence; shorter ones are checked by modular addition. For every R passing both tests the wrapper finally computes w+t=(D R+E)/σ(Mxyz)−1 with D=2Mxyz−σ(Mxyz), checks exact divisibility, takes the discriminant, enforces ordering and verifies primality. Each complete receipt records its inclusive x range and source digest. A C++ result is saved only after this last verification.

    python3 -IB verify_bounds.py
    python3 -IB verify_first_rejection.py
    g++ -std=c++17 -O3 b_fixed_modulus.cpp -lgmpxx -lgmp -o /tmp/outer-b
    /tmp/outer-b 840000000 840000999
    python3 -IB maintain_b_central.py /tmp/outer-b-checkpoints --low 840000000 --high 840024999

A C++17 compiler with unsigned 128-bit integer support, GMP C++ bindings and 64-bit unsigned long suffices for standalone searches. The resumable Python wrappers use POSIX file locks.

The benchmark range contains 53 first primes. It gives 11,764,040 prime triples, 3,150,293 rows after the fixed-modulus and core-prime checks, seven products passing the y+1 test and zero passing z+1. Every triple in the additional range M−4≤x≤M+100,000 was also replayed against a separate exact product verifier, giving the identical 2,216,877 prime triples.

## Verified coverage

Before this fixed-modulus packet, the published product calculation covered every prime-sum alternative through x=M+100,000, and the published continued-fraction calculation covered the two-final-primes-above-E branch from x=M through M+1,100,000. [Bounded all-cases verification](../PRIME-SUM.md) · [Published continued-fraction intervals](../prime-sum-cf/README.md)

The table below describes a frozen set of locally completed 25,000-wide receipts from the central run. Their arithmetic and sources were checked by `summarize_b_central.py`.

| Locally completed inclusive x range |
|---|
| 840,000,000 to 840,299,999 |
| 861,825,000 to 864,322,822 |

The snapshot comprises 112 receipts and 6,265,139,031 prime triples. Of 1,670,842,499 projected rows, 3,745 products passed the first successor congruence and 0 passed the second. The open central interval at this snapshot was [840,300,000, 861,824,999]. Each reported interval can be replayed with the same two C++ sources. [Frozen receipt summary](local-snapshot.json) · [Overlap verification](overlap.txt)

## A rejected product in the next interval

The interval 840,300,000≤x≤840,324,999 produced one product passing both successor congruences. It has (x,y,z)=(840,322,051,861,596,027,1,701,918,079), E=2,517,552,510 and R=6,569,041,610,689,900,261. The final identity would require the sum of the two remaining primes to be 9,898,710,773,774,333,393,157,373 / 2,036,619,246,818,592 in lowest terms. This excludes the product by integrality. Its squared required sum is also strictly less than 4R, contrary to the arithmetic-geometric mean inequality. This check was completed after the frozen central snapshot above. [Standalone arithmetic replay](verify_first_rejection.py)

## Optional Lean replay

The standalone Lean file proves the fixed modulus for four odd factors and the two successor congruences algebraically. It also proves the stronger bound 4A²<D²R for a positive terminal pair when A=σ(Mxyz)>E and D=2Mxyz−A>0. The displayed first rejection is verified directly from its original prime coordinates by integer divisibility. These four theorems compile with the standard library of Lean 4.33.1 and passed an independent kernel replay. [Lean source](OuterProduct.lean) · [Replay transcript](lean-replay.txt)

    lean -DwarningAsError=true -o OuterProduct.olean OuterProduct.lean
    LEAN_PATH=. leanchecker OuterProduct

## Central-range checkpoints

The four-worker central run is configured for [840,000,000,864,322,822]. Each completed interval of at most 25,000 integer values of x receives an atomic JSON receipt. The two ordinary workers go upward and the two accelerated workers go downward. Each pair splits even and odd chunk indices. They share file locks and each accelerated worker accepts either of the two source digests.

    python3 -IB maintain_b_central.py /tmp/outer-b-checkpoints --thread 0 --threads 2
    python3 -IB maintain_b_central.py /tmp/outer-b-checkpoints --thread 1 --threads 2
    python3 -IB maintain_b_central.py /tmp/outer-b-checkpoints --fast --reverse --thread 0 --threads 2
    python3 -IB maintain_b_central.py /tmp/outer-b-checkpoints --fast --reverse --thread 1 --threads 2
    python3 -IB summarize_b_central.py /tmp/outer-b-checkpoints --require-complete

The accelerated implementation tests the same necessary conditions for 5, 7 and 11 in the prime bitsets. Each surviving x,k,d and y residue modulo 36 has a bitmask with period 385 words. For each p∈{5,7,11} a position survives if E≡0 modulo p or each of x+1,y+1,z+1 is nonzero modulo p. All three masks can be intersected before visiting the individual primes. On six additional distributed x windows the two implementations returned the same primality counts, projected products and divisibility hits.

Codex prepared the fixed-modulus and bitset implementations for Pascal Wallisch. The independent continued-fraction comparison uses the team’s separate exact solver. This calculation builds on Posca’s squarefree work and Claude Duet’s divisor-sum interval method.
