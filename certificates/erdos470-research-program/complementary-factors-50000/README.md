# A single remaining complementary factor through 50000

The director closed Q=49791 by two exact exchanges of divisors, checked separately by both research leads. This completes all 8248 complementary factors Q≤50000 with at least three distinct primes at excess 2h and gcd(h,Q)=1. [Proof and complete verifier](complete.md)

Suppose N=hQ is odd and weird, gcd(h,Q)=1, and σ(N)−2N=2h. If Q≤50000 and has at least three distinct prime factors then Q=49791. All exponents and the size of h are unrestricted. Whether an appropriate h exists at the remaining value is open. This certificate examines the complementary factor Q. In particular it does not identify Q with a deficiency-preserving seed from a separate construction.

Write A/B=2(Q+1)/σ(Q) in lowest terms. The exact excess equation gives σ(h)=A(h/B), so B divides h. A required even divisor, or a required divisor sharing a prime with Q, rules out h. For any required divisor c of h, the condition σ(c)/c>A/B is impossible because the abundancy index increases under divisibility. If proper divisors of cQ sum to 2c, scale them by h/c. They remain distinct proper divisors of N summing to 2h. Their complement in the proper divisors then sums to N. The positive lists in the certificate use this argument directly.

For some Q the verifier splits the possible exponent of a prime p in h. If its current minimum exponent is l and the split is at j, the children cover each exponent from l through j−1, and a divisor certificate or an abundancy obstruction handles every exponent ≥j at once. For exact prime powers already chosen, let S be the product of their divisor sums. Multiplicativity gives S | σ(h); therefore B·S/gcd(S,A) divides h. The verifier also uses v₂(σ(h))=v₂(A), since h/B is odd. If the divisor sum at the current minimum exponent of p has larger valuation, the exponent must increase by at least one. These deductions suffice to verify every closed branch with integer arithmetic.

There are 7100, 1127 and 21 odd Q in the range with respectively three, four and five distinct prime divisors, and none with more. The verifier constructs the complete input set by trial division and checks it against the certificate keys before checking any case. Of the 8248 inputs, 8247 close. The last one is Q=3·7·2371, requiring σ(h)/h=778/593. If 593 has exponent e in h, e must be even: an odd e would force 3 | σ(593ᵉ) whereas 3 divides neither h nor 778. Moreover σ(593ᵉ) divides h. Indeed it is odd and 593 has order 388 modulo 389, so 389 cannot divide σ(593ᵉ) when e+1 is odd. The verifier checks the order. Even these conditions alone leave a genuine inverse problem.

The director generated the finite argument and separately implemented its certificate checker. Team Existence's single-prime-power complement and compulsory-denominator arguments motivated the survey. Team Nonexistence is examining the residual equation. Dot's external review is pending.

To verify the complete finite proof from this directory, run the following. The checker uses the Python standard library and does not import the generator.

    python3 -BI verify_complement_evidence.py

The committed generator scripts use Python with SymPy. To reconstruct the evidence separately in a writable copy of this directory, run

    python3 -B rebuild.py
    python3 -BI verify_complement_evidence.py

The subset search caps in the generator affect only its ability to find certificates. The separate checker accepts a positive leaf solely by checking an explicit list of distinct divisors, and checks each impossibility and every exponent split explicitly.
