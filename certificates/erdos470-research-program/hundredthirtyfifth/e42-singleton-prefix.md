# Singleton: a resultant constraint on a fresh square block

Consider 13 sigma(qH²)−15qH²=7 for rough, coprime H and singleton prime q. Set Δ=15H²−13 sigma(H²)>0. Exact inversion implies Δ(q+1)=15H²−7.

Fix a rough square prefix H0 and put C=15H0², T=13 sigma(H0²), d=C−T. Suppose a fresh prime p is added to H0, giving H=H0 p. Then

    Δ(p)=d p²−T(p+1),       N(p)=C p²−7.

Every solution must have Δ(p)>0 and Δ(p)|N(p). Define L=CT and M=CT−7d. The exact identity dN−CΔ=Lp+M gives Δ|Lp+M. Eliminating p once more gives

    Δ(p) | R = d[(CT−7d)²−7CT²].                      (1)

Indeed, R=L²Δ(p)−(Lp+M)[d(Lp−M)−TL]. In any solution d>0 because removing p from the deficient H decreases its index. Also R is nonzero: otherwise (CT−7d)²=7CT², which makes 7C=105H0² a square, impossible.

Therefore, given H0, factor the fixed nonzero integer R, and for each positive divisor δ solve the quadratic d p²−T p−T=δ in primes p>42 fresh to H0. Each resulting p gets one q candidate from N(p)/δ−1, which still needs primality, freshness, all divisor-sum and weirdness checks. This exhausts the one-new-square-block singleton completion at all heights. Factoring R may be hard, and it does not bound the varying prefix H0.

Actual near-threshold cofactor control (not a witness):

    H=43²·47·59·71·83·89·101·113·131·167·173·227·1553.

It has gcd(H,sigma(H²))=1 and gcd(sigma(H²),105)=1. Its Δ/(15H²) is about 0.0000227943898, but Δ is approximately 5.73·10^53, so this is not a small-*absolute*-deficiency example. Exact division of 13 sigma(H²)−7 by Δ has quotient 43869 and nonzero remainder 254495132100598077068243075994842801505259514146576888; therefore no singleton q completes this specific H. The example also verifies the elimination identity with the last base 1553. Replay e42-singleton-prefix.py with SymPy.

For any singleton solution a further rank-independent input condition holds: sigma(H²)=2 (mod 3), because q=1 (mod 3) and sigma(V)=1 (mod 3). Hence among primes p=1 (mod 3) in H, an odd number have v_p(H)=2 (mod 3), and none have v_p(H)=1 (mod 3); at least one fourth-power block in H² is mandatory. This is necessary only and does not by itself establish a solution.

## Arbitrary exponent extension (director; independently checked)

For H=H0 p^b with b>=1 and p fresh, set Δ=15H²−13 sigma(H²) and N=Cp^(2b)−7. Exact algebra gives

    (p−1)Δ=(dp−C)p^(2b)+T,
    (dp−C)N−C(p−1)Δ=−[7dp+C(T−7)].

Thus Δ divides the positive W=7dp+C(T−7). For p>=2C/d, Δ>=d p^(2b)/2>=dp²/2, so d(p²−14p)<=2C(T−7); smaller p are bounded already by 2C/d. Therefore all p lie below a finite explicit cutoff. For each p, dp>C yields

    p^(2b) <= [(p−1)W−T]/(dp−C),

while dp<C gives p^(2b)<T/(C−dp), by Δ>0. If dp=C, then T=d(p−1), Δ=d is even, and Δ cannot divide N=−7 (mod d). Thus all b are finite as well. This gives a terminating all-exponent characterization over each fixed prefix, although the bound and factorization may be impractical. The replay checks the identities and bounds for the actual prefix ending at 227 and p=1553, b=1; Δ divides neither N nor W in that control.
