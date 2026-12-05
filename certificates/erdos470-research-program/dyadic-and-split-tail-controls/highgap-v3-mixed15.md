# Exceptional conductor 3: a 2-adic exclusion and a mixed-supplier control

**Subsequent obstruction:** the entire exceptional-conductor 3 square-tail lane is impossible, including the illustrative target below. The mixed supplier remains a valid local factorization control, but cannot be lifted to the exact target even modulo 16. See the final section.

Let X=40005=3²·5·7·127, A=13335, B=13312, and target E=240030=6·40005. Suppose an exact high-gap completion N=XU exists with U square, gcd(X,U)=1 and P⁻(U)>E. The normalized equation is

    Bσ(U)=A(U+3).

The fixed quadratic character is Q(√−3), because sf(2E·sf(X))=3. Every odd output prime of σ(U) outside X must be 1 modulo 3. The exception 5 must be retained: it divides both X and E and is inert in Q(√−3).

Because U is an odd square coprime to 15, U≡1 mod3 and U+3 is a 5-adic unit: −3 is a nonsquare mod5. Hence v₃σ(U)=v₅σ(U)=1. There is exactly one 3-supplier and exactly one 5-supplier. Odd successor lengths and LTE show the 3-supplier has base 1 mod3 and its successor has v₃=1; the 5-supplier has base 1 mod5 and successor has v₅=1.

Let s be the 5-supplier. Φ₅(s)|σ(U) contains precisely one 5. All other odd prime factors of Φ₅(s) are 1 modulo 3: the only inert prime divisor of X is 5. Thus Φ₅(s)≡5≡2 mod3, which forces s≡1 mod3 (if s≡−1, the sum 1+s+...+s⁴ is 1 mod3). Therefore s≡1 mod15. It can supply both 3 and 5 using a successor divisible by 15, with v₃ and v₅ both one, or else a distinct 3-supplier is needed. The quadratic-character test alone does not rule out this mixed topology.

## Concrete factorwise-compatible prefix

Take s=343261>240030, with s≡1 mod15, ord₇(s)=ord₁₂₇(s)=3, and successor length 15. It supplies every prime in {3,5,7,127}:

    Φ₃(s)  = 3·7·13²·19·127·13759
    Φ₅(s)  = 5·2776700984645101869721
    Φ₁₅(s) = 151·25120801021·104307291691·487157442221805597481.

All listed outputs apart from the allowed inert divisor 5 and the ramified divisor 3 are 1 mod3. `highgap_v3_mixed15_control.py` proves primality of s and all listed factors recursively using full-factorization Lucas certificates and trial primality at the leaves; it verifies the factorization, exact output congruences, and gcd(s,σ(Xs¹⁴))=1.

This is a **deficient prefix**, not a candidate solution. Its exact genuine excess σ(Xs¹⁴)−2Xs¹⁴ is

    −43439885942218179183995166198322210248963365098996368203389526880253124146892730.

The normalized target residual Bσ(s¹⁴)−As¹⁴−40005 is 0 mod 3,5,7,127, but 5 mod13, 20 mod23 and 284 mod512. The exact equality and an abundant high-gap extension remain open. In particular this control verifies factorwise splitting for a single mixed block; it does not claim a compatible residual or infinitude.

The high-gap size condition itself makes this construction hard: every fresh prime base is >E, so each of its prime-power index factors is <(E+1)/E. Exact integer comparison shows 13312(E+1)^414≤13335E^414; therefore **any** completion in this conductor-3 target has at least 415 distinct tail bases. For the specific s^14 prefix, 13312σ(s^14)(E+1)^413≤13335s^14 E^413, so at least 414 additional distinct bases are necessary. These are coarse saturation bounds, not an assertion that such a completion exists.

## Uniform 2-adic exclusion

For any odd square U and any positive actual excess E=6m, σ(XU) is divisible by 16 because σ(X)=79872 is divisible by 16. Since X≡5 mod8 and U≡1 mod8, the identity σ(XU)=2XU+6m gives

    6m ≡ −2XU ≡ 6 (mod 16), hence m ≡ 1 (mod 8).

In the exceptional-prime conductor v case the known squareclass identity is sf(m)=sf(13335v). Because m is odd, its square factor is odd and m≡sf(m) mod8. For every odd prime v, including v|13335, sf(13335v)≡13335v≡7v mod8: when v divides 13335 this uses v⁻¹≡v mod8. Consequently **v≡7 mod8** is necessary. In particular conductor 3, and all other v≡3 mod8, are excluded for every excess and every square-tail rank. Conductor 23 survives this check.

Equivalently, conductor 3 gives m=4445z² and E=26670z². Its residues modulo 16 are only 0,8,14, while any exact solution requires E≡6. The displayed s=343261 supplier is still a correct output-factor control, but no subsequent square blocks can fix this 2-adic obstruction.
