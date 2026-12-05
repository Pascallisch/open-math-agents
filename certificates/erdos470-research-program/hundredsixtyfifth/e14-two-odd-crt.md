# Two odd blocks with a unique 7 supplier: a certified local control

Set

    A=5²·7⁴·89²·97⁴,
    q=811,
    r=2480015735930564111886690721368313,
    N=3A q³ r.

Both fresh bases q,r are proven prime. The exponent pattern has exactly two odd fresh blocks, with q exponent 3 and r exponent 1. It satisfies q=19 mod 24, q=6 mod 7, 4|(3+1), q=r=1 mod 3, and neither q nor r is 11 or 13. The q block has 7-adic sigma valuation exactly one; the 3,5,7,89,97 and r blocks supply no 7. Thus q is the unique 7 supplier. The full gcd is gcd(N,sigma(N))=7.

The output factorization is

    sigma(N) = 2⁶·7·11²·13·29·31²·41·617·2801·8011·262321·L,
    L=112727987996843823267576850971287,
    r+1=2·11·L.

All displayed factors are proven prime. Because A is square, N=3qr·(sqrt(A)q)². Every odd output prime ℓ other than 7 has the necessary target character (−21qr/ℓ)=+1. The control also matches the exact target congruence

    sigma(N)−2N = 14

modulo each of 256, 7⁵, 5, 89, 97, 11, 13, 29, 31, 41, 617, 2801, 8011 and 262321. These are exact local checks, not evidence of global equality. In fact

    N        = 167046497033610209164171659634036104332071398112569173355225,
    sigma(N) = 329656617684485504204674485960425088847933522810805863035584,
    sigma(N)−2N
       = −4436376382734914123668833307647119816209273414332483674866.

The control is deficient, so it is neither an E14 equality nor a weird-number witness.

## Inverse construction

With A,q fixed and a singleton partner r, write K=3Aq³ and C0=4sigma(A)sigma(q³). The exact residual is the *linear* expression C0(r+1)−2Kr. At a prime ℓ|C0 with ℓ∤14K, a necessary target congruence gives r=−7/K mod ℓ. At ℓ in {5,89,97}, which divide K but not C0, it gives r+1=14/C0 mod ℓ. The unique 7 supply lets the 7⁴ target congruence be divided by 7, yielding r=99 mod 343. Compatible 2-adic and mod-3 choices are r=57 mod 64 and r=1 mod 3.

CRT combines these local restrictions into

    r = 31306284399315728283755051309113
        (mod 54415765589583297413398570445760).

The displayed r is the representative at offset 45. The prime-output characters were then checked factor by factor, including the extra prime L of r+1; the arithmetic progression does not itself guarantee that new output factors split. Matching the extra powers 256 and 7⁵ is incidental and directly checked.

Replay `python3 e14-two-odd-crt.py`. It uses only Python integer arithmetic and `e14-two-odd-crt-lucas.json`, a 53-node recursive full n−1 Lucas certificate proving every input and output prime. It reconstructs sigma(N), verifies gcd, all output signs and target congruences, and confirms the exact negative excess. Additional fresh blocks or other exponents are not excluded by this control.
