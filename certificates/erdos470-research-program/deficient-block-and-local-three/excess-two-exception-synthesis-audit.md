# Excess-two half-threshold exceptions: independent audit

Assume N is an odd strictly primitive solution of σ(N)=2N+2 and an ordered pair in the half-threshold theorem `ninetyfifth/result.md` is exceptional. Its two branches reduce to the following necessary forms; neither form is known to exist.

**A.** y>1 is odd almost-perfect, p=2y+1 and q=yp−2 are fresh primes, a=b=1, and 3|y. Here N=ypq has N≡99 mod144 and, more strongly, 3^12|y.

**B.** H=yp^a is odd almost-perfect, q=2H−3 is prime, 3∤H, p≡1 mod24, 24|a, 2y=σ(p^a)+p and σ(y)=p^a+p−1. Every prime divisor of σ(p^a), and every prime divisor of a+1, is ±1 mod8. Here N=Hq≡23 mod24. All block coprimality, strict primitivity and threshold hypotheses from the half-threshold theorem remain in force.

For A the deficient-perfect cofactor has odd deficiency g dividing 2, hence g=1 and p=2y+1. For a=1 the exact excess equation gives q=yp−2; if 3∤y, y is 1 mod3 and p>3 is divisible by 3. To exclude a=2,3, write

    D_a=2yp^a−σ(yp^a)=1+σ(p^(a−1)).

The exact equation gives D_a(q+1)=2(yp^a−1); q is odd, so D_a|(yp^a−1). Modulo D_a, p^a≡2−p, hence D_a divides f=2y²−y+1. At a=2, D_a=p+2 and 2f≡14 mod p+2, requiring p+2|7, impossible. At a=3, D_a=p²+p+2 while f=(p²−3p+4)/2 lies strictly between 0 and D_a. The theorem already excludes a≥4.

For the residue in A, y is an odd square divisible by 9, so y≡9 or 81 mod144. Inserting p=2y+1 and q=yp−2 in both cases gives N≡99 mod144. To obtain 3^12|y, every prime r|σ(y)=2y−1 satisfies (2/r)=1 and is 1 or 7 mod8, a known almost-perfect output condition cited in `almost-perfect-local-output.md`. If a₃=ν₃(y) is 2 mod4, σ(3^a₃)≡5 mod8, impossible as a product of such primes. Thus 4|a₃. The case a₃=4 is excluded by σ(3⁴)=11², and a₃=8 by σ(3²)=13 dividing σ(3⁸); 11 and 13 are forbidden output primes. Therefore a₃≥12. Consequently p≡1 mod 2·3^12 and q≡−2 mod 3^12.

For B, the half-threshold identity makes g=2H−σ(H) an odd divisor of E=2, hence g=1, and q=2H−3. Since q is prime and H>1, 3|H would force q=3 but H=3, impossible for the square H; thus 3∤H. Reducing 2y=σ(p^a)+p mod3, with a even and y square coprime to 3, first excludes p≡−1 mod3 and then gives 3|a. Reducing mod p gives 2y≡1 mod p; as y is a square, (2/p)=1. The theorem gives p≡1 mod4, so p≡1 mod8. Now σ(p^a)≡a+1 mod8 and 2y≡2 mod8 force 8|a. Thus p≡1 mod24 and 24|a. This 24-strengthening uses the actual square y, equivalently g=1; it does not transfer without that hypothesis to an arbitrary negative-determinant branch. H≡1 mod24 then gives q≡23 mod24 and N≡23 mod24.

Finally if r|σ(p^a), then ord_r(p) divides odd a+1, so (p/r)=1. From 2y≡p mod r, with y square, (2p/r)=1 and hence (2/r)=1. Thus r≡±1 mod8. If ℓ|a+1 is prime, σ(p^(ℓ−1)) divides σ(p^a), and since p≡1 mod8 this factor is ℓ mod8; being a product of primes ±1 mod8, ℓ is itself ±1 mod8. The director supplied the two-branch synthesis and requested the independent residue audit; the general almost-perfect prime-output criterion has prior attribution in the earlier note.
