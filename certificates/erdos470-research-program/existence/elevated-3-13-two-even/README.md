# Exact 3^13 block: at most two even bases

Suppose N is odd, 3^13 exactly divides N, σ(N) has exactly two odd prime divisors, and 3 is the only prime with odd exponent greater than one. If N has at most two even-exponent prime bases, then N is deficient. No gcd condition is used.

Indeed σ(3^13)=4·547·1093, so the two outputs are fixed. If r≤353 is an even-exponent input, choose an odd prime d dividing e+1. The odd integer σ(r^(d−1))>1 divides σ(N). Since r<547, neither output divides r or r−1. Any output dividing this repunit therefore has multiplicative order exactly d modulo that output. The exact enumeration in check.py leaves only r=11,151,271,293,353, with d=13,3,13,13,13. For each, removing both 547 and 1093 from σ(r^(d−1)) leaves an integer greater than one. Hence each is impossible, and every even base exceeds 353.

Every other odd-exponent input is a singleton. If its successor has no odd factor it is a Mersenne prime 2^a−1 with odd a≥3, except the already included 3. Their reciprocal sum is at most (8/7)Σ_(a odd≥3)2^(−a)=4/21, so their index product is at most 21/17. Otherwise its successor has the form 2^a547^b1093^c with a≥1, b+c≥1. Dropping primality, its reciprocal mass is at most

    T=(1094/1093)(1/546+1/1092+1/(546·1092)) < 0.002752.

The corresponding singleton product is at most 1/(1−T). Both even blocks together contribute less than (353/352)^2, and the elevated block contributes less than 3/2. Even allowing overlaps in these upper bounds,

    σ(N)/N < (3/2)(21/17)(353/352)^2/(1−T) < 1.868626 < 2.

The exact arithmetic is replayed by `python check.py` (SymPy). This excludes precisely the fixed 3^13 elevated block under the stated exponent-count assumption, not every elevated 3 block.
