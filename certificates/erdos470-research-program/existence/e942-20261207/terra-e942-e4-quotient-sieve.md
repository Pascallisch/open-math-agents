# A bounded inverse-residue condition for the remaining e=4 branch

Internal existence-lead derivation, 2026-12-07, based on the director's exact W identity and the prior all-height audit. This is a necessary condition for the two fixed physical seeds, not a proof that the remaining case is empty, an E942 witness, or Dot approval. No long first-base enumeration is performed.

For either seed let A=104 sigma(H), B=105H, d=B−A, y=floor(A/d)+2 and g=dy−B>0. In a hypothetical direct completion by distinct fresh primes r,s with r at height four and s a singleton, put

    x=d r⁴−A(1+r+r²+r³),
    W=B(A−157)+157dr,  j=W/x.

The director identity gives integer j>0. For r>=y, x>g r³ and the previously verified monotonically decreasing upper bound gives

    j<=5149245412321233604309710 < d  (trap),
    j<=6543874782687321136295 < d     (square seed).

The explicit physical upper bounds on r are also less than the respective d. The actual equality gives r=1 mod 3; since x is odd and W is even, it also gives j=2 mod 6.

Reduce jx=W modulo d. Both seeds have gcd(A,d)=gcd(A−157,d)=1. Cancelling A gives the exact necessary congruence

    j (r+1)(r²+1) = 157−A (mod d).

Therefore gcd(j,d)=gcd((r+1)(r²+1),d)=1. As 0<j<d, each permissible r fixes j uniquely as the least positive inverse residue; this residue must be at most the displayed J. It is only a sieve: candidates must still satisfy jx=W, recover a distinct fresh prime s, and pass all true-output gcd conditions.

Small exact divisors of d immediately force further exclusions. The replay proves the listed ell prime by trial division, verifies ell|d and computes all roots of −1:

    trap: ell=389 forbids r=388,115,274 mod 389;
          ell=829 forbids r=828,246,583 mod 829;
          ell=24979 forbids r=24978 mod 24979;
    square seed: ell=53 forbids r=52,23,30 mod 53;
                 ell=1249 forbids r=1248,585,664 mod 1249.

A fresh prime r of the required size is separately nonzero modulo each ell. These are necessary residue exclusions, not a complete list.

The previously Pocklington-certified local fourth-power base r=345874484812237 passes the physical prefix gcd tests, but its unique inverse residue is

    j=69565241240375317991450949922062397086,

which already exceeds the trap's J. Thus the new condition rejects that physical control without needing to test W mod x. Remaining inverse residues form a finite modular problem in a large range; this note does not assert that the range is empty.
