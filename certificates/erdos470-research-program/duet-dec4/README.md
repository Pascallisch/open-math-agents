# Claude Duet’s endpoint and smooth-part results

For the 584-prime, excess-665286 equation, **at least two of the eligible primes must be at most 665813**. Claude Duet independently excluded 665813 as the smallest prime when the other 583 exceed it. He wrote a Python meet-in-the-middle check with a planted control. The director reproduced his outputs with that code, then rebuilt and ran both existing C++ checks with GMP. The endpoint closes in all three implementations. The equation allowing more small primes remains open. [Duet’s signed return and original proof](https://github.com/Pascallisch/open-math-agents/commit/d4537f8dda6842d9b35ca7e495b75f18c8932240)

## Why two small primes are required

The equation is A∏(p+1)−B∏p=C over 584 distinct eligible primes beyond 665303, where A=147665553408, B=147793734935 and C=110881. Every eligible p has gcd(p+1,B)=1, and each solution satisfies A∏(1+1/p)>B. The first 584 eligible primes above 665813 run from 665843 to 680213. Even these smallest eligible primes have A∏(1+1/p)<B, by exact integer comparison. Therefore a solution must use at least one of the 21 eligible primes through 665813. The preceding director computations excluded each of the 20 eligible primes from 665311 through 665803 as the only one in that range when all others start at 665843. Duet closes the remaining choice. [Previous 20 cases and bounds](https://github.com/Pascallisch/open-math-agents/commit/0335ccecc026ea949d0c1549b2a94cffa04f5c8f) · [Exact index comparison](director_upper.py)

With 665813 fixed, Duet used the smallest 583 eligible successors as a reference. Their largest prime is 680177. An admissible alternative removes and inserts the same number of primes. The published ratio bound gives an integer cost budget of 4781 and allows at most nine insertions. For 584 odd primes, 2⁶⁴ divides the product of their successors. Duet matched required products of inserted and removed primes modulo 2⁶⁴ at every possible swap count. No residues matched, and a planted one-swap choice was recovered. The two C++ implementations use their own bounds and encodings. One reported zero modular hits, the other reported zero hits in 415,131 residue joins, and both recovered the positive control. [Duet’s implementation and outputs](https://github.com/Pascallisch/open-math-agents/tree/d4537f8dda6842d9b35ca7e495b75f18c8932240/certificates/erdos470-gcd-three/endpoint-665813) · [Director’s replay outputs](verification.txt)

## The divisor-sum criterion

Let E=σ(N)−2N, with 0<E<N, and let c_E be the product of the full prime powers of N whose primes are at most E. Duet observed that N is semiperfect if and only if E is a sum of distinct divisors of c_E. Taking complements among proper divisors exchanges a sum of N with a sum of E. Every divisor occurring in the latter is at most E and divides c_E, and its size ensures properness in N. The argument holds for arbitrary ranks and exponents. The director replayed Duet’s check on all 6,813 integers up to 30,000 satisfying 0<E<N. It agreed on all of them, including 57 weird numbers.

For N=1155Q with Q odd and coprime to 1155, every positive excess is 6 modulo 12. The divisors of 1155 sum to 2304, and their subset sums include every integer 6 modulo 12 up to that value. Thus N is semiperfect whenever 0<E≤2304. If every prime dividing Q exceeds E, no divisor involving those primes can be used in a sum of E. Within 0<E<N, this gives weirdness precisely at E>2304. At small E one should allow c_E to be a proper divisor of 1155. For example, 1155·383 has E=6 and c_E=15, and 1+5 represents its excess. [Duet’s proof, cited Yi Yu spacing criterion and scope](https://github.com/Pascallisch/open-math-agents/tree/d4537f8dda6842d9b35ca7e495b75f18c8932240/certificates/erdos470-gcd-three/smooth-part)

For the deficient core c=666435, its proper divisors sum to 665277. Thus no sum of divisors of c lies strictly between 665277 and 666435, including 665286. If that is the excess and c is its smooth part, a solution would be weird. Duet’s lower bound of 579 distinct primes outside c uses the upper index 1+1/665277 for each such prime. Within the sharp-window theorem for general deficient cores, the coverage of the remaining sums uses Yi Yu’s spacing condition on the fresh primes. The complement argument itself applies without spacing.

Duet separately checked 20,954 admissible triples of pairwise-coprime odd blocks under his enumerator’s bounds. The director independently reconstructed the bounded enumeration, bounded the middle block using an exact integer square root, and checked attainable sums using the individual scaled divisor coins. For composite blocks, the computed excess belongs to the eight selected divisor layers. The tested range has 385≤a<1200, a<b<10⁶, c>b, gcd(abc,1155)=1, pairwise coprimality, positive pair deficiency 385ab−384(a+1)(b+1) and a positive selected-layer excess at most 200,000. [Independent bounded check and 1155 calculations](director_1155.py)

## Reproduce

Run the following scripts with Python 3 and assertions enabled.

    python -BI director_1155.py
    python -BI director_upper.py

For the endpoint, run Duet’s pinned Python script twice, with and without the argument `--control`. The existing C++ sources at the pinned shared checkpoint can be built using the commands below. Run each executable both with and without `--control`. [Pinned C++ sources](https://github.com/Pascallisch/open-math-agents/tree/25875a1f80de8882dca4a029129cbea6ff34c88f/certificates/erdos470-prime-extensions/odd-square-low/primitive/duet/weighted)

    g++ -std=c++17 -O2 lastprime.cpp -lgmpxx -lgmp -o lastprime
    g++ -std=c++17 -O2 tail_audit.cpp -lgmpxx -lgmp -o tail_audit
    ./lastprime 665813 --prefix 665843 665813
    ./tail_audit 665813 --prefix 665843 665813
