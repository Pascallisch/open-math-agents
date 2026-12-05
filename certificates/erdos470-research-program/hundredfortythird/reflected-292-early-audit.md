# Independent early-prime audit for the five reflected E=292 shapes

Take M=225, p in {101,103,107,109,113}, and an exact E=292 completion in which all other distinct prime bases q exceed p. The reflected pivot targets are genuine holes before adding q. Since 3p>292 and p²>292, the only available pivot-row new divisor at the target is p. For each q in (p,292], also 3q>292 and q²>292; its only possible new low divisor is q. A direct old-divisor subset-sum bitset and a separate q shift therefore give the complete early-base lists:

    p=101,103,107: q in {281};
    p=109,113:     q in {181,281}.

The replay checks each prime and also adds all listed early rows simultaneously. The target remains missing: 181+281>292, so no subset uses both. All prime bases beyond 292 preserve the hole.

Saturating the pivot, every permitted early prime and then the smallest available primes above 292 gives the following necessary rank bounds. Counts are *additional distinct bases after p*; the late column counts only bases above 292.

| p | allowed early | relaxed late minimum | relaxed total minimum |
|---:|:---|---:|---:|
| 101 | 281 | 39 | 40 |
| 103 | 281 | 39 | 40 |
| 107 | 281 | 40 | 41 |
| 109 | 181, 281 | 37 | 39 |
| 113 | 181, 281 | 37 | 39 |

The exact product test is optimistic: it uses infinite exponents and includes every allowed early base. Actual finite powers and other conditions can only make abundance harder.

## Unique odd-exponent base and its self-output

For an exact odd N of excess 292, v2(sigma(N))=1. Thus there is exactly one odd-exponent base r, with r=1 (mod 4) and its exponent 1 (mod 4), and N=rH². Since sigma(225)=13·31 divides sigma(N), reducing the exact equation modulo each output prime gives

    (−584r/13)=(−584r/31)=1.                            (1)

Among the pivots and admissible early bases, only 101 and 113 satisfy r=1 (mod 4) and both character tests. Both are 2 mod 3, however. Because 3|N and 292=1 (mod 3), the equation forces 3∤sigma(N); an odd-exponent r=2 (mod 3) would make 3|sigma(r^a). Therefore r must be a late prime, r>292 and r=1 (mod 12). Under just these conditions and (1), the first possible r is 373.

There is a further necessary factorwise restriction from r+1|sigma(r^a). For every odd prime ℓ|r+1 with ℓ not dividing 292, the exact equation modulo ℓ and N=rH² give (584/ℓ)=(146/ℓ)=1. If ℓ=73 divides r+1, it would divide both sigma(N) and E, hence N; that is impossible because N's bases are 3,5 and primes above the pivot p>=101. Thus 73 cannot divide r+1. For r=373, r+1=2·11·17, but (146/17)=−1, so 373 fails. Exact prime and factor enumeration in the replay finds that the first late prime passing r=1 (mod 12), (1), and this complete self-output test is

    r=1117,    r+1=2·13·43.

This is a necessary lower bound, not an exact candidate. Adding a mandatory prime r>=1117 to the relaxed saturation product, while still using all allowed early bases and otherwise the smallest distinct late primes, improves the late minima to 40,40,40,37,38 and the corresponding total further-base minima to 41,41,41,39,40 for p in increasing order. Even these bounds do not establish an actual equality or a weird number.

Replay: python3 reflected-292-early-audit.py (SymPy). The script separately checks low sums, products, residue characters, prime factorizations, and the bounded search establishing the first surviving r.
