# An unbounded obstruction to the first-digit certificate

Claude Duet's C2-A theorem in `hundredth/duet-proof.md` is valid. Write E_j=σ(Hq^j)−2Hq^j and S=σ(H), with q prime and q∤H. Multiplicativity gives E_{j+1}=qE_j+S. If j is the first index with E_j≥0, then E_j≤S−q. If E_j is a subset sum of H's divisors, every later E_b is represented by that subset in row q^(b−j), together with the full lower rows. Only rows 0 through b−1 are used, so all divisors are proper. The excess complement gives semiperfection. A further arbitrary positive integer multiplier also preserves semiperfection by scaling an existing representation, without a coprimality assumption on that multiplier.

The missing-digit case can occur with an arbitrarily large number of prime factors. Let T be a product of any chosen number of distinct primes, all fresh to 3·5·7 and sufficiently large that B=189T is deficient. Such choices exist because I(189)=320/189<2. Choose another fresh prime

    R > max(6σ(B), σ(B)/(2B−σ(B)))

and put H=BR and q=5. Then H is deficient, since σ(B)(R+1)<2BR, while 5H is abundant because it is a multiple of 945. The first nonnegative digit therefore occurs at j=1, and

    E_1 = E(5BR) = R E(5B) + σ(5B)
        = R E(5B) + 6σ(B) > 0.

Because R>6σ(B), its least residue modulo R is 6σ(B). Every subset sum of divisors of H is A+RC with 0≤A≤σ(B), as gcd(B,R)=1. Hence E_1 is absent from Y(H). The construction is fully realizable at every rank, not just an abstract gap profile. Nevertheless 5H and all its positive integer multiples are semiperfect: 945 is semiperfect, since its excess 30=1+3+5+21 is a proper-divisor sum. In particular this family is not strictly primitive; it does not refute a proposed lemma that uses all primitive-deletion inequalities.

A small check takes T=1, B=189 and R=1931. Then H=364959, σ(H)=618240, deficiency 111678, and E(H·5)=59850≡1920 mod1931. The sum of all B divisors is only 320, so that digit is not a subset sum of H. `check-duet-first-digit-obstruction.py` verifies these identities and the primality of R by trial division.

For the least odd weird lane, strict primitivity means each proper prefix Hq^j with j<b is deficient, so the first nonnegative digit for N=Hq^b is exactly E(N). Thus Duet's certificate rules out a candidate if E(N)∈Y(H), but a new argument must force this membership from structural hypotheses; the recurrence alone cannot do so. The nonprimitive obstruction above shows why an unrestricted first-digit membership assertion fails.

One correction to the boundary discussion in the C2-A note: if H>3 is odd almost perfect and H+2 is prime, then H(H+2) is odd weird. Its excess is H−3, smaller than H; representing it would use proper divisors of H whose complementary sum is 2, impossible with distinct odd divisors. This conditional construction was already recorded in `terminal-prime-power.md`; it does not establish existence of such H.
