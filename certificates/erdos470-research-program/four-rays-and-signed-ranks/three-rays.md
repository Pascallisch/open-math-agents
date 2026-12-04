# Three divisor families with a fully explicit threshold

For every odd b>1 coprime to 3 and different from 5, put j=1+v₃(b²−16) and M=3^j. Every E≥b(M−1)/2 with E≤3^t and t≥j is a sum of distinct coins r·3^i with r in {1,5,b} and 0≤i<t. This drops the requirement that a product 5b be a divisor. In an odd N with v=v₃(N)≥1, it suffices that 5 and b both divide N/3^v and b(M−1)/2≤E=σ(N)−2N≤3^(v+1). The size inequalities force v+1≥j because b≥7, and E<N. Taking complements among the proper divisors proves semiperfectness.

For clarity, the two-family multiple-of-three case even has a direct induction. Write D={0,1,5,6} and A_k for the k-digit sums in alphabet D. Every integer m from 0 to 3^k−1 lies in A_k+{0,2}. This holds at k=0. If m=3s+r with 0≤r≤2 and s lies in A_(k−1)+{0,2}, the new units contribution r or r+6 belongs to D+{0,2} in all six cases. Therefore 3m itself lies in A_(k+1) by using 0 or 6 in its units column. The endpoint 3^t uses digits 6,1 at levels t−2,t−1 for t≥2. This confirms directly why every positive multiple-of-three excess at most 3^(v+1) rules out weirdness for an odd multiple of 15.

Here is Team Nonexistence's proof for all residue classes. The [five-state table](uniform-five.md) says that while a prefix has a single carry, a new digit either keeps it single or takes it into the permanently accepting component. In the former case its only coin-column value is 1 or 5. Modulo M=3^j the low words whose carry remains single are therefore precisely the residues

    U = (M−1)/2 + 4C,       C = {sum of ε_i·3^i for 0≤i<j, each ε_i in {0,1}}.

There are 2^j of them, since 4 is a unit and the elements of C are distinct modulo M. From the third family the low j levels provide corrections y in bC, also with 2^j distinct residues and all at most b(M−1)/2. If every difference E−y missed the permanent component then E−bC would equal U modulo M. Compute centered second moments of these finite sets modulo M. The denominator 2^j is a unit. Independent binary digits give Var(C)=(1+9+⋯+9^(j−1))/4, also a unit. Equality would force b²≡16 modulo M, contrary to the chosen j. Hence a correction exists. Pad E−y to t ternary digits, which keeps it accepted after the first j digits. If E−y=3^t, use the explicit endpoint identity. All selected coins are distinct.

The director obtained an exact target-dependent refinement. At any precision M=3^j with j≥1, equality E−bC=U can occur **if and only if**

    b² ≡ 16 (mod M)   and   4E+b+6 ≡ 0 (mod M).

The extra necessary condition follows by taking first moments, since mean(C)=(M−1)/4. Conversely the first congruence makes b equal to 4 or −4 modulo M: their difference 8 is prime to 3. Under either sign the second congruence gives the required translation, using C=(M−1)/2−C. Thus one may choose j=1+min(v₃(b²−16),v₃(4E+b+6)), sometimes lowering the target threshold substantially. These congruences characterize failure of this low-digit correction to enter the permanent component only. Other representations may still exist.

There is a uniform quadratic bound in b: at most one of b±4 is divisible by 3, so M≤3(b+4). The theorem concerns excesses in the specified range and allows all other prime factors and exponents of N. The existence question for odd weird numbers remains open. Team Nonexistence derived the third-family argument. The literature scout audited its variance, bounds and endpoint. The director independently derived the first-moment refinement and verified the finite sets and actual divisor sums. [Independent exact replay](three_ray_audit.py) · [Results through modulus 6561](three-ray-audit.txt)
