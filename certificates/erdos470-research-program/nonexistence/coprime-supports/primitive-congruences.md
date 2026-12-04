# Primitive odd squarefree abundance with a prescribed core and residue

**Theorem.** Let C be odd and squarefree with I(C)=σ(C)/C<2 and gcd(C,σ(C))=1. Fix a positive modulus M, a unit s modulo M, a bound B, and ε>0. There is a primitive abundant odd squarefree multiple N of C such that each new prime exceeds B, gcd(N,σ(N))=1, and

    2 < I(N) < 2+ε,                     σ(N)−2N ≡ 2s mod M.

The same congruence and support conditions are attainable with I(N) in any specified nonempty open interval contained in (I(C),2). All moduli in the proof are fixed before the final large-prime interval is chosen.

## Producing a deficient prefix that already passes the congruence

Factor M=QD where Q consists of the prime powers of M whose bases divide C, so gcd(Q,D)=1 and Q is odd. The case M=1 permits empty modulus conditions throughout. A finite coprime-index squarefree extension of C can be placed in any preassigned open index interval above I(C) by the [progression and coloring construction](coprime-extension.md). To see this, first append only primes so large that no single factor 1+1/p can skip that interval when crossing its lower endpoint. The construction supplies unbounded index and preserves coprimality at every ordered prefix. Use this to get A₀, with all new primes exceeding M, B, and all primes of C, at an interior point of the prescribed interval below two. Corrections can be taken so large that the total corrected index stays inside it.

First append a large prime a≡−1 mod D and a≡1 mod A₀, producing H=A₀a. The moduli are coprime and the progression is reduced. Then D|σ(H), and no prime conflict is introduced. Append two or three further large correction primes. For each p|Q their values r must initially satisfy

    ∏(r+1) ≡ 2s/σ(H) mod p.

This target is nonzero since p divides H and gcd(H,σ(H))=1. As in the [core correction construction](coprime-extension.md), every unit modulo p≥5 is a product of two, or of three, nonidentity units. At p=3 choose the number of factors to give the required sign. Choose all except the last corrective prime in the resulting reduced progressions mod p, and congruent to 1 mod D and at every other current base outside Q. Write V for the product including these primes and U=σ(V). Fix the last correction r by solving

    (U−2V)r+U ≡ 2s mod p^a,             p^a exactly dividing Q.

The slope is a unit, since p|V and p∤U. Its solution reduces to the prescribed r mod p, so r is a unit and r+1 avoids p. Independently require r≡−s/V mod D, and r≡1 at each other current base outside Q. Choose an arbitrarily large prime in the resulting reduced progression by Dirichlet. All these conditions are consistent since D is coprime to every current base. The corrected A=Vr satisfies σ(A)−2A≡2s mod Q and mod D. In fact D|σ(A) and A≡−s mod D. This proves the deficient open-interval assertion. It also allows A to be chosen with positive log deficit η=log(2/I(A)) as small as needed below.

## A primitive crossing with a fixed number of factors modulo K

Choose a reduced prime progression q≡−2 mod Q and q≡1 mod D. Put K=lcm(2,ord_Q(−2)), using order 1 when Q=1. Appending any K-multiple number of these primes preserves A and σ(A) modulo Q, since the new element and its divisor sum there are −2 and −1. It preserves A modulo D and keeps D|σ(A). The primes in this progression already avoid −1 at every current base dividing Q. Its density among all primes, after avoiding −1 at each other current base, is

    d = (1/φ(M)) ∏_{p|A, p∤M} (p−2)/(p−1) ≥ 1/(3φ(M) I(A)).

The last inequality follows from the telescoping product in the [extension lemma](coprime-extension.md). Hence d>1/(6φ(M)). For every sufficiently large X we can take a mutually compatible pool of these primes in [X,X^(3/2)] of total log weight at least

    d log(3/2)/8 > c = log(3/2)/(48φ(M)),

where each prime has weight w(p)=log(1+1/p). This is exactly the two-color construction in the extension lemma, with PNT in finitely many progressions for the now fixed prefix. Choose the preliminary A with 0<η<c/4.

Partition the pool into consecutive dyadic shells starting at X; truncate the last shell at X^(3/2). The weight in any one shell [Y,2Y] is O(1/log X), since the ordinary prime number theorem bounds all primes there by O(Y/log Y). Take the first shells up to total weight ≥2η. They use at most 2η+O(1/log X), leaving more than c/3 for large X. There are O(log X) shells. One later shell therefore has weight at least c'/log X for a fixed c'>0. Keep that shell as a reserve and, if necessary, discard one prime to leave an even count 2m. Its weight W still satisfies W≫1/log X, W=O(1/log X), and m≫Y/log X since each weight is ≤1/Y. All constants can depend on M and the fixed prefix.

From the earlier shells take a prefix of primes whose total weight differs from η−W/2 by at most 1/X. For large X this target is positive and less than the earlier available 2η. Accordingly the remaining deficit T differs from W/2 by at most 1/X. Write w₁>⋯>w₂ₘ for the reserve weights and p₁<⋯<p₂ₘ for the corresponding primes. Since pᵢ₊ₘ−pᵢ≥m and −w'(x)=1/[x(x+1)],

    ∑_{i≤m} (wᵢ−wᵢ₊ₘ) ≥ m²/[2Y(2Y+1)] ≫ 1/(log X)².

Thus the sums of the smallest and largest m reserve weights bracket W/2 by margins ≫1/(log X)². Change m to an integer k between m−K+1 and m such that k plus the already selected number of earlier-shell primes is 0 mod K. Each extreme k-term sum differs from the corresponding m-term sum by at most K/Y. The extremes still bracket T strictly for sufficiently large X.

Pass from the k smallest weights to the k largest by single replacements. Each increase is at most w(Y)−w(2Y)<w(2Y), the last inequality following from (1+1/(2Y))²>1+1/Y. At the first crossing of T the log-index overshoot is positive and less than w(2Y). Equality to the threshold cannot give an odd squarefree perfect integer: two or more odd primes give 4|σ(N) but 4∤2N; a single odd prime is deficient. All selected prime factors are at most 2Y and every factor has log weight at least w(2Y). Removing any prime therefore makes N deficient, proving primitive abundance. Finally I(N)<2exp(w(2Y))=2+1/Y, so arbitrarily large X supplies the requested error ε.

## Consequences for local tests of exact excess two

For any prescribed M, choose an odd prime t>max(M,3); extend the modulus to Mt and choose s≡1 mod M, s≡2 mod t. Then the primitive abundant construction has E=σ(N)−2N≡2 mod M but E≡4 mod t, hence E≠2. With M=j! and ε tending to zero, this gives genuine positive-excess controls with E≥j!+2, E tending to 2 in every p-adic metric, and I(N) tending to 2 in the real numbers. They all may contain the same prescribed deficient core and their new prime bases may be required to tend to infinity. Meeting all these limits still leaves the integer equality E=2 open.

Alternatively choose a nested sequence of deficient prefixes Aⱼ with I(Aⱼ) increasing to 2 and impose modulus lcm(j!, Aⱼσ(Aⱼ)) in choosing Aⱼ₊₁. At each stage take s=1. Then E(Aⱼ) tends to 2 in every p-adic metric, and Aⱼσ(Aⱼ) divides E(Aᵢ)−2 for all i>j. The core extension construction also permits the stronger N≡−1 mod σ(C) by imposing this explicitly at the D-correction when the modulus contains σ(C), since gcd(C,σ(C))=1.
