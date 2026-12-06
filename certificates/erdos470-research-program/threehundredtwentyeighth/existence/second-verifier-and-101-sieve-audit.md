# Second early lane verifier and first-lane 101 sieve

Static review of `verify-second-profile.py` and `verify-second-factors.py`, with independent direct enumeration of the three deleted modular states. Scope is the inherited fixed 13² core, ordered five fresh singleton primes, height >3·10³², and both the established early-crossing and output restrictions. The complete verifier was not rerun here.

The reconstruction generates the second-crossing prefix and third prime independently of the pole-window filter. Its exact records are compared as dictionaries with every original CRT record, then the 25 modular masks are applied. The final two primes u<v give positive divisor factors z=Du−s, y=Dv−s of the independently reconstructed resultant; strict z²<resultant is precisely u<v. Equality is correctly discarded. All smaller positive divisors are generated from reconstructed factors; a possible exact integer pair is treated as unresolved without assuming its primality. Each resultant is exactly reconstructed from its prime powers, and each distinct prime factor receives a recursive complete-factorization Lucas certificate. All 3264 expected keys must have precisely one exact receipt. This check is conditional on the independently audited generation, CRT and height endpoint formulas, and is not an unrestricted rank result.

Independent direct residue checks of the three deletion records:

- (113,827,216661), modulus 11: two (sum,product) residues (4,0),(10,8), neither possible for two units.
- (113,827,227951), modulus 73: (28,64),(47,63),(66,62), none possible for two units.
- (113,827,303703), modulus 8: (4,7), impossible for two odd roots.

The modulus-5,7,13 masks correctly forbid both zero and −1 for the final fresh primes: those primes exceed 97, and an input 5,7,13 dividing the seed cannot divide the final sigma when the core deficit is 6. Other odd prime masks require units, and the 8 mask requires odd roots. The independent reconstructing source also checks each modulus is below the terminal lower bound.

For first crossing p=101, sigma(H)=2H−6 and 101|H imply 101∤sigma(H). Thus every subsequent q,r,u,v avoids −1 mod 101. This already removes 15 of the original 1042 q at prefix gcd stage; it does not supply 15 new exclusions.

There is a stronger cheap slot-level filter for the first-lane CRT sequence. In the verifier notation x=169, w=2196, m=105·101·q·r, C=8·102·(q+1)(r+1), and integer k advances by step 4C m/g with g=gcd(4Cw,m). Necessarily C,w are units mod 101, v_101(m)=1 and v_101(g)=0. Let R=uv=(wk+39)/m and L=u+v=(xk+3)/C−R−1. Along a full 101-slot cycle, dR=4Cw/g is a unit and dL=−dR mod 101. Moreover L+R+1=(xk+3)/C≡−3/(wC)≠0, since wk+39≡0. Therefore Δ(i)=(L+i dL)²−4(R+i dR) is a quadratic in i with nonzero discriminant 16(dR)²(L+R+1). It has square value for exactly 50 or 51 of the 101 slot classes, including zero. An actual integer pair must pass it, so this safely removes about half of long first-lane slot progressions, without proving an entire state impossible. For the top (101,5801,18144527) record, (dR,dL,L+R+1)=(86,15,7) mod 101 and precisely 50 classes pass. The product and root nonzero restrictions may remove further classes.
