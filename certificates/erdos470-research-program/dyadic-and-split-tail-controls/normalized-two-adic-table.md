# Normalized square-tail 2-adic table

Independent check of the director's observation. Assume coprime positive integers A,B with B even, and an odd square U satisfying

    Bσ(U)=AU+m,   m>0,   b=v₂(B)≥1.

A and σ(U) are odd, so v₂(AU+m)=b and m is odd. Modulo 2^(b+1), multiplication by A⁻¹ yields the exact restriction

    U ≡ −m A⁻¹ + 2^b (mod 2^(b+1)).

Write d=sf(Am). Its square factor is odd, so d≡Am mod8. As U≡1 mod8 and A²≡1 mod8:

* b=1: AU+m≡2 mod4, hence Am≡1 mod4 and d≡1 mod4.
* b=2: AU+m≡4 mod8, hence Am≡3 mod8 and d≡3 mod8.
* b≥3: AU+m≡0 mod8, hence Am≡7 mod8 and d≡7 mod8.

Thus b=1 excludes an exceptional odd-prime negative-discriminant conductor; b=2 restricts it to v≡3 mod8; b≥3 restricts it to v≡7 mod8. This is a necessary local condition only.

For X=40005, A=13335, B=13312=2^10·13, d=sf(13335m), so v≡7 mod8. Conductor 3 is excluded at all excesses and ranks in the square-tail slice, whereas conductor 23 survives. The explicit mixed length-15 supplier in `highgap-v3-mixed15.md` remains an exact output-factor control but cannot satisfy the target equation even 2-adically.
