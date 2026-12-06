# Audit: the multi-block terminal's parity gate

Let R=∏p_i^{e_i} be a product of distinct odd prime powers and suppose

    tR−a=sσ(R),

where t,a are odd and s>0. Put K=∑v₂(e_i+1). For an even e_i, σ(p_i^{e_i}) is odd and v₂(e_i+1)=0. For odd e_i, LTE gives

    v₂(σ(p_i^{e_i}))=v₂(p_i+1)+v₂(e_i+1)−1 ≥ v₂(e_i+1).

Hence v₂σ(R)≥K. If all e_i are even then σ(R) is odd and R is an odd square, so R≡1 mod 8.

If v₂(s)+K≥2, the exact equation forces tR≡a mod 4; t is odd and invertible there, so R≡a t⁻¹ mod 4. If that residue is 3, an odd number of odd-exponent input primes are 3 mod 4. In particular at least one contributes one additional factor 2 in the LTE formula, giving v₂σ(R)≥K+1. If the residue is 1, the number of such primes is even. With none, v₂σ(R)=K exactly; with any, there are at least two and v₂σ(R)≥K+2. Thus valuation K+1 is impossible in this latter case.

Equivalently, under the stated base-gate hypothesis, a proposed R≡3 mod 4 must satisfy v₂(tR−a)≥v₂(s)+K+1; when R≡1 mod 4, valuation v₂(tR−a)=v₂(s)+K+1 is forbidden. The all-even case additionally requires R≡1 mod 8 and v₂(tR−a)=v₂(s). These are necessary tests; they are not a replay of an external height search and do not establish its coverage or output.

In the supplied R272 code, its tested equation Sσ(R)=2TR−6 becomes tR−1=sσ(R) after the explicitly checked divisions t=T/3, s=S/6. The mathematical gate applies when those checked prefix assumptions hold. No claim about the remainder of the external code or its numerical execution is made here.
