# Coprime squarefree extensions and finite congruences

Write I(A)=σ(A)/A. All integers in the statements below are odd and squarefree. No odd weird number is asserted to exist.

## Divergent extensions with no divisor-sum conflicts

Given any A with gcd(A,σ(A))=1, any reduced residue b modulo h with gcd(h,A)=1, and any lower bound B, one can extend A with primes above B in b mod h, preserving gcd(N,σ(N))=1 and making I(N) arbitrarily large. The primes can be appended in increasing order with the coprimality holding at every prefix. The underlying obstruction between distinct primes p<q is p | q+1. A larger odd prime cannot divide p+1.

For the finite current support S, the primes x≡b mod h satisfying x≠−1 mod p for all p∈S have relative prime density

    d = (1/φ(h)) ∏_{p∈S} (p−2)/(p−1).

This follows from the prime number theorem in the finitely many fixed progressions modulo h∏S. By partial summation their reciprocal mass in [X,X^(3/2)] tends to d log(3/2). Choose X above B, h and all existing primes, large enough for the mass to exceed half this limit and for X^(3/2)+1<X². Orient an edge from p to q for smaller selected primes in the block when p divides q+1. Every vertex has at most one earlier neighbor, as q+1<X². Processing in increasing order, color each vertex with one of two colors different from its earlier neighbor when it has one. Either color is conflict-free. Choose the color class with larger reciprocal mass, at least d log(3/2)/4, and append it. Since log(1+1/p)≥1/(2p), the log index increases by at least d log(3/2)/8.

The increase in the index itself is at least log(3/2)/(24φ(h)) in every block. Indeed

    φ(h)d I(S) = ∏_{p∈S} (p−2)(p+1)/(p(p−1)) ≥ 1/3,

by insertion of the omitted factors at all integers n≥3. The product over 3≤n≤m equals (m+1)/(3(m−1)). Use exp(t)−1≥t to obtain the claimed bound. Independent choice of X at each step leaves the required prime sizes dependent on the current support. Trial enumeration of blocks terminates by the progression-density calculation.

## Every finite coprime core can pass its excess-two tests

For every finite C with gcd(C,σ(C))=1, every B, and every T, there is an N divisible by C having new primes above B, gcd(N,σ(N))=1, I(N)>T, and

    σ(N) ≡ 2 mod C,       N ≡ −1 mod σ(C).

In particular Cσ(C) divides σ(N)−2N−2. The congruence modulo σ(C) includes one extra power of two in N+1 when σ(C) is even compared to the necessary divisibility σ(C)|2(N+1).

Apply the extension just proved with h=1 and all new primes above σ(C) to obtain A divisible by C, already of index >T. Now gcd(A,σ(C))=1. Append two or three fresh primes r. Modulo σ(C) prescribe their product to be −A⁻¹, by choosing all but one congruent to 1. Independently, for each p|C prescribe the product of their r+1 to be 2σ(A)⁻¹ mod p. This is a unit since gcd(A,σ(A))=1. At p≥5 every target λ in the multiplicative group is a product of two nonidentity units: take u outside {1,λ} and then λ/u. Three also suffice, by choosing a first nonidentity factor. At p=3 the only nonidentity unit is −1; choose two or three according to the required parity. The resulting r≡u−1 mod p is nonzero and differs from −1 mod p.

The moduli p|C and σ(C) are coprime. Require r≡1 mod each base t|A/C as well, and then r≡1 modulo each already appended correction prime. The resulting progressions are reduced by the Chinese remainder theorem. Choose progressively larger primes therein by Dirichlet, past B and σ(C). Their product finishes both congruences and preserves coprimality. When C=1 use two primes and omit all empty conditions.

Iteration gives a nested tower A_j of unbounded index in which A_j σ(A_j) divides σ(A_i)−2A_i−2 at every later i>j. Indeed A_j|A_{i−1} and σ(A_j)|σ(A_{i−1}) for this squarefree nested tower. The exact excess at each finite stage remains unknown until its integer divisor sum is evaluated; no equality to two follows from the tower divisibilities.

## Primitive abundance at every fixed modulus

For any positive integer M and lower bound B there is a primitive abundant odd squarefree N with every prime above B, gcd(N,σ(N))=1, and

    σ(N)−2N ≡ 2 mod M,       0 < (σ(N)−2N)/N ≤ 2/B       (B>0).

Choose a prime r>max(B,M,3) in the class −1 mod M. Start at r and append the divergent coprime sequence in the class 1 mod M. Every prefix has N≡−1 mod M and M|r+1|σ(N). Stop at the first prefix of index >2. Equality to 2 cannot occur for any intermediate prefix: for two or more odd primes its numerator σ is divisible by four whereas 2N is not, and a single prime is deficient. Deleting the largest prime returns to the previous deficient prefix; deleting any other prime decreases the index more. Hence N is primitive abundant. If the last prime is P, then I(N)≤2(1+1/P)<2+2/B. Proceeding further instead gives arbitrarily high abundancy while retaining the same exact congruence.

Thus no fixed finite collection of universal congruences excludes all such primitive abundant integers. Nor can propagation restricted to all bases of a preassigned core give a uniform upper bound on the attainable index. These observations leave tests depending on the entire final support and the size of the absolute excess open.

## Approaching the exact abundancy index

Starting from any coprime-index deficient squarefree C, there is a nested sequence of deficient squarefree multiples with index strictly increasing to 2. Every later multiple passes the excess-two congruences of every earlier core. Given a current core, choose a target α between its index and two with α arbitrarily close to two. Start the divergent extension far enough out that multiplying by 1+1/p at the first crossing of α leaves a positive margin below two. Choose the two or three corrective CRT primes so large that their combined index increase is smaller than that margin. Iterating with α tending to two gives the result. The same crossing and correction argument reaches arbitrarily small fixed open intervals above two. It controls relative abundance. Determining the integer excess still requires the exact divisor sum.
