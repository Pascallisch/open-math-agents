# Exact constraints on the folded prefix

Assume V>1 has every prime factor at least L=393401 and satisfies 8633V-8064 sigma(V)=1. Then gcd(V,sigma(V))=1, since any common divisor divides the left side. Since 8633=89*97, the equation also gives sigma(V)=28 mod 89 and 82 mod 97. Both are quadratic nonresidues, and neither modulus divides sigma(V). Therefore for each ell in {89,97}, an odd number of complete prime-power factors sigma(p^a) are quadratic nonresidues mod ell, and none vanishes. Since p>=L, p is a unit mod ell; for p not 1 mod ell this forbids ord_ell(p) dividing a+1, while for p=1 mod ell it forbids ell dividing a+1. In particular no odd-exponent p block has p=-1 mod 89 or 97.

These character conditions alone cannot force two supplier blocks: a singleton p with p=27 mod 89 and p=81 mod 97 gives sigma(p)=28 and 82 in the respective fields, and Dirichlet supplies arbitrarily large such p. This is a finite-modulus control, not an exact-equation witness.

There is also a rank-independent support lower bound on the already folded cofactor: omega(V)>=26823. Indeed sigma(V)/V=(8633-1/V)/8064 >= (8633-1/L)/8064, whereas saturation yields sigma(V)/V < (L/(L-1))^omega(V). The following exact Python integer comparison verifies that 26822 factors do not suffice:

    L=393401
    assert 8064*L*L**26822 < (8633*L-1)*(L-1)**26822

Consequently W=906465 V>393401^26823. This counts prime factors already folded into W; it is not a bound on the separate remaining 106 primes.

For each p^a exactly dividing V, reduce the equation modulo p to obtain p | 8064 sigma(V/p^a)+1. In particular if V were a single prime power then p |8065=5*1613, contrary to roughness. This congruence and the output restrictions are necessary only; no contradiction or exact witness is claimed.
