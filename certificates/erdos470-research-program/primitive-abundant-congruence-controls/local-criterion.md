# Every fixed-modulus obstruction for a squarefree exterior

Let U be any fixed odd positive integer, R≥2, and E a nonzero signed integer. For k the product of R distinct odd primes coprime to U consider

    2U k − σ(U) ∏_{p|k}(p+1) = E.                              (1)

At positive E this is the deficient terminal equation, and E=−2 is the original odd excess-two problem with a specified cofactor. For every prescribed modulus m and every prescribed lower bound on the exterior primes, there exist such primes satisfying (1) modulo m if and only if the following conditions hold. The tuple may depend on m.

* Write g=gcd(2U,σ(U)). Require g|E and put a=2U/g, b=σ(U)/g, e=E/g.
* Require E≡2 modulo 4 and require gcd(b,e) to have no odd prime factor.
* If 3|a and 3∤e, require e≡−b·2^R modulo 3. If 3∤a and 3|e, require a≡b·2^R modulo 3.

In particular the actual excess-two equation σ(Uk)=2Uk+2 has arbitrary-large-prime solutions modulo every fixed m exactly when gcd(U,σ(U))=1 and, if 3|U, σ(U)2^R≡2 modulo 3. For deficiency two the sign on the right of this last congruence changes. At a genuine deficiency-four core σ(U)=2U−4, the 4→2 squarefree terminal is everywhere locally soluble exactly when 3∤U or R is odd. These are congruence classifications. The integer equalities and prime factorizations of an actual solution remain global conditions.

## Prime powers and lifting

Failure of g|E is seen at modulus g. For the other necessity statements one can prescribe a multiple of g times the prime power in question and divide out g. It suffices for existence to solve the normalized polynomial

    a ∏x_i − b ∏(x_i+1) = e

in unit residues at each prime power. The coefficients a,b are coprime.

At any odd prime ℓ dividing both b and e, no unit tuple works since ℓ∤a. For ℓ∤a and ℓ∤e, put x₁=−1 and choose the remaining units so that a∏x_i=e, possible at every power of ℓ since R≥2. When ℓ∤a and ℓ|e assume b is a unit. Modulo ℓ it suffices to factor a/b as a product of values 1+1/x_i drawn from the nonzero residues other than 1. At ℓ≥5 every unit is a product of two such values: choose the first to avoid both 1 and the target and use its quotient for the second. At any larger number of factors fix the additional values at 2. At ℓ=3 the only possible value is 2, giving exactly the indicated condition. The derivative in any of the x_i is nonzero at the resulting root because, after division by the common nonzero product a∏x_i=b∏(x_i+1), it equals 1/x_i−1/(x_i+1).

If ℓ|a, b is a unit. At ℓ|e set one x_i=−1 and all others to 1. The derivative in the first is a unit. At ℓ∤e require the product of the x_i+1 (again drawn from all nonzero residues except 1) to equal −e/b. The same product argument gives existence at every ℓ≥5 and the displayed necessary condition at three. The derivative is a unit since the other successors are nonzero. In each of these derivative cases one can lift through every power of ℓ by holding the other variables fixed and solving the linear equation for that coordinate with unit coefficient.

Since U is odd, v₂(g) is zero or one. In the original equation the left side is always 2 modulo 4, so this is necessary. If a is odd then e is odd under the stated condition, and fixing the first R−1 variables odd makes both numerator and coefficient odd when solving for the last variable. If a is even then v₂(a)=v₂(e)=1. Choose x₁≡3 modulo 4, so the product of the first R−1 successors is divisible by four, also when R=2. Divide the equation by two and again solve for the last odd unit with an odd coefficient. This gives a solution at every power of two. Combining the unit classes by the Chinese remainder theorem and choosing distinct large primes in each progression by Dirichlet completes both directions.

For E=±2, g|E is equivalent to gcd(U,σ(U))=1, and e has no odd prime factors. In either of the two 3-adic cases that yields precisely σ(U)2^R≡−E modulo 3 when 3|U, with no condition otherwise. For D=4, E=2, g=2, a=U, b=U−2 and e=1. The final case follows.

The [brute-force verifier](check-squarefree-terminal-local.py) enumerates actual unit tuples through their pair of products at moduli 16, 27, 25, 49 and 11. It compares all 8,250 projected membership tests for R=2,3,4, fifty actual odd cores and eleven right sides with the local criterion. [Receipt](squarefree-terminal-local.txt)

The director independently checked this argument, including the parity conditions and lifting at two. [Primitive abundant extensions](result.md)
