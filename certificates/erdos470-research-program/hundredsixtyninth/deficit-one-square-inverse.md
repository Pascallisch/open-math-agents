# Fixed-square-prefix inversion for normalized deficits

Let A be an odd square with 3∤A, S=sigma(A), and let p be a fresh odd prime. For B=A p^(2e), e>=1, define D=3B−2sigma(B). Reduction modulo p and p² gives the exact necessary conditions

    p | 2S+D,       (2S+D)/p = D (mod p).                (1)

Indeed sigma(p^(2e))=1+p mod p², while p² divides B. These conditions hold for every exponent e>=1 and do not assume a terminal-prime bound, an abundance estimate, or any prime-rank cutoff. They turn each fixed (A,D) into a finite factor test.

Take the actual raised square core A=5²·7⁴·89²·97⁴. Then S=62222717238639001 and

    2S+1 = 3·223·186017091894287.

For D=1, p=3 is forbidden by 3∤B. For p=223 and p=186017091894287, the respective residues of (2S+1)/p modulo p are 212 and 669, not 1. Thus **no** B=A p^(2e) satisfies 2sigma(B)=3B−1, for any fresh prime p or exponent e. This is a fixed-prefix result, not an exclusion of additional fresh prime blocks or of other core exponents.

## A bounded split-denominator extension

For a singleton q with 2sigma(Bq)=3Bq+w, w in {1,7}, the exact equation gives D(q+1)=3B−w. The requested necessary filters have D=1 mod 12 and require every prime factor ℓ of D outside {2,3,w} to satisfy (3w/ℓ)=1. Applying (1) to all D<=1000 in those classes for the same A gives:

| w | split D values tested | (D,p) passing (1), p fresh and 3∤B |
|---:|---:|:---|
| 1 | 48 | none |
| 7 | 30 | (49,17), (445,13) |

For an E14 weird witness, p=13 is disallowed because 1+13 represents 14. The p=17 option also fails: already 3A·17²−2S(1+17+17²)=−1711021579752014939<0, and increasing the 17 exponent increases the index, so D cannot be positive. Thus this fixed A with only one fresh square block gives no requested E2/E14 weird generator among these split D<=1000. The bound on D and the shape are essential parts of the scope.

Replay `python3 deficit-one-square-inverse.py` with SymPy. All factored 2S+D are <2^64; the script reconstructs each exact factorization and verifies every factor with SymPy's deterministic 64-bit primality test. The exact congruence, split-prime checks and overshoot comparison are then integer computations. No precursor equality or witness is asserted.
