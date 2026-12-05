# Square identity and all-output-clean m=6 control

This is a certified finite local control, not a solution of 8633V−8064sigma(V)=1. Let

    r=9473,  a=5,  R=1+r+...+r⁵=76292796547752930054,
    q=1437488828916334639166987,
    Z=41q=58937041985569720205846467,
    V=r⁵Z²,
    k=393056404065624260953695537171846016.

Direct exact arithmetic verifies

    8633 Z² = r+kR,             k=16000 (mod 16128),
    8064 | r−1+k r⁵,           V=5513 (mod 8064),
    gcd(V,sigma(V))=1,         gcd(V,906465)=1,
    14632r⁵ < 8633Z².

Thus the fixed-odd-block square identity, the integrality and oddness condition on its required sigma(Z²), and the square-dominant inequality hold simultaneously. The complete output factorization is

    sigma(V)=2·3²·7·13·19·1579·1723·51907·29909419·L,
    L=q²+q+1=2066374133259255197863580686268593182087909825157.

All factors displayed are prime and every odd output prime ℓ satisfies (8633r/ℓ)=+1. The total sigma contains 3² here, not 3³, because this q=2 mod 3 and L is not divisible by 3.

The required sigma(Z²) and its actual value do **not** agree:

    actual   = 3560362631605696705918949522440786052737468628745511,
    required = 3718279601290523128255753314134008533521923831096015.

The exact precursor residual is

    8633V−8064sigma(V)−1
      = 97154485260151571359543140453986774345319494326321614769265937399011149824.

Also sigma(V)=58 mod 89 and 6 mod 97, rather than the exact precursor's required 28 and 82. These failures separate the control from an actual equality or weird-number witness.

## Construction and certificate

With 41 fixed as one factor of Z, the congruence

    8633·41² q² = r+16000R  (mod 16128R)

imposes both the square identity and k=16000 mod 16128. Its modulus is 1230450222722159255910912. A square-root class is 207038606194175383256075; adding one modulus gives q above. The actual sigma factors are then checked individually, not inferred from their product.

Replay `python3 m6-square-clean-strong.py`. It uses only Python integers and `m6-square-clean-strong-lucas.json`, a 39-node recursive full n−1 Lucas proof of q, r, and the smaller output primes. L is certified separately by Pocklington: L−1=q(q+1), the fully known prime factor F=2q exceeds sqrt(L), and base 2 satisfies the required modular and gcd tests for both prime divisors 2,q of F. Thus primality of the 161-bit L does not rest on a probable-prime test. The verifier reconstructs sigma(V), checks all output characters and exact congruences, and confirms the nonzero residual.

A weaker earlier control satisfying the square identity and all output signs but failing k integrality is retained separately as `m6-square-clean-control.py` and `m6-square-clean-lucas.json`; the stronger control above supersedes it for this local purpose.
