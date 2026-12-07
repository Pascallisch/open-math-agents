# One new base at arbitrary height after the norm prefix

Internal existence-lead calculation, 7 December 2026; independent review and Dot approval are outstanding. This concerns only the fixed prefix G of the Max handoff. Let B=104 sigma(G), A=105G-B. The independently replayed exact quantities satisfy A>0, B>157, floor(B/A)=130111113649, A=0 mod 599 and B-157=292 mod 599.

Let r>942 be a new prime coprime to G and e>=1. The exact target for Q=G r^e becomes

    B sigma(r^e) - (A+B)r^e = 157.

At e=1 this requires A r=B-157, which is impossible mod 599.

For e>=2, rearrange the left side as

    (B-Ar) r^(e-1) + B sum_{i=0}^{e-2} r^i.

If Ar<=B, this is at least B>157, so Ar>B. On the other hand the exact equation makes sigma(r^e)/r^e greater than (A+B)/B, while sigma(r^e)/r^e<r/(r-1). Thus A(r-1)<B, giving B/A<r<B/A+1. The only possible integer is floor(B/A)+1=130111113650, which is even and cannot be the prime r>942. Consequently this prefix has no one-new-prime completion at any positive exponent.

The director's independent two-base all-heights method, replayed in `terra-all-heights-replay.py`, addresses exactly two distinct new prime bases. Neither result excludes three or more.
