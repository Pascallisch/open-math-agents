# Actual m=6 local control with two square blocks

This is a finite arithmetic control, not a solution of the precursor equation. Take

    V=9473^5 · 41² · 167892661².

The exact values and complete output factorization are

    V        = 3614671416887926729001040659038464061193,
    sigma(V) = 3705375617854835127394136423687107839486
             = 2·3³·7·13·19·1579·1723·51907·29909419·9395981928517861.

The factors arise from sigma(9473^5)=2·3²·7·13·19·1579·51907·29909419, sigma(41²)=1723, and sigma(167892661²)=3·9395981928517861. The control has

    gcd(V,sigma(V))=1,
    V=5513 (mod 8064),
    sigma(V)=28 (mod 89),    sigma(V)=82 (mod 97),
    (8633·9473 / ℓ)=+1 for every odd prime ℓ|sigma(V).

The two square bases and r are all distinct primes. The second square base has residues 181 mod 8064, 35 mod 89, and 17 mod 97; these congruences were used for targeted construction. Direct multiplication verifies all displayed requirements.

The exact residual is

    8633V−8064sigma(V)−1 = 1325309359612080984159667888866222622664064,

so the precursor equality does not hold. The control only establishes compatibility of the listed congruences, coprimality, prescribed exponent shape, and all actual odd-output character tests; it does not establish abundance, a weird number, or an unrestricted family.

Replay `python3 m6-two-squares-control.py`. It uses only Python's integer arithmetic and an adjacent 25-node Lucas certificate `m6-two-squares-lucas.json`. For each asserted prime n, the certificate recursively proves the complete factorization n−1 and provides a witness a satisfying a^(n−1)=1 mod n and gcd(a^((n−1)/p)−1,n)=1 for every prime p|n−1. Thus all prime-input and output assertions, including 9395981928517861, are checked without relying on a probable-prime call or an external package. The verifier also reconstructs the entire sigma factorization and computes the Jacobi symbols directly.
