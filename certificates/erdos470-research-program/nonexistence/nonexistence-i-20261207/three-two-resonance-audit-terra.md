# Resonance λJ=D² in the (3,2) crossing

7 December 2026. The director supplied the all-D resonance reduction and the sharp normalized threshold. This independently checks its algebra and physical scope against the exact-C identity in `first-abundance/actual-excess-ii/seventh-crossing-true-excess.md`. No rank census or long computation was run; review pending.

Let p<q be odd primes and let reduced 0<A<B, C>0 satisfy the strict (3,2) crossing Aσ(p³q²)=Bp³q²+C. Put D=B−A, λ=Dp−B and J=Apq−B(p−1)(q−1). Under λ>0 and resonance λJ=D², gcd(A,B)=1 gives gcd(D,λ)=gcd(D,B)=1, so

    λ=1, J=D², B=Dp−1,
    q=(Dp−1)(p−1)−D².                                  (1)

As p−1 is even and q odd, D is odd and B even. Therefore resonance is impossible whenever the reduced B is odd, including the construction equation 104σ(Q)=105Q+157 with B=105M/g odd and g|157. The notation D here is a **normalized denominator difference**, not automatically the actual physical cofactor deficiency.

The exact q-deletion numerator after inserting (1) is

    (D+1)(D²−2)+(2D²+2D−1)p−p².                         (2)

Strict deficiency requires (2)<0. For D=1, (1) gives q=p(p−2), impossible for distinct p<q. For odd D≥3, the positive constant term in (2) implies p>2D²+2D−1.

At D=3, (1) gives A=3p−4, B=3p−1, q=3p²−4p−8. Substitution in the *actual* shifted equation gives

    C=72p³−p²−297p−228.                                  (3)

Strict q-deletion requires p²−23p−28>0, so prime p≥29. The polynomial (3) is increasing there, giving C≥1746326. Equality is attained by a **rational crossing** p=29,q=2399,A/B=83/86: q is prime and the full shift is 1746326; the one-prime deletion gaps are −16418433/4840124041 and −146/58509211. This does not exhibit a physical cofactor of that rational index.

For odd D≥5, p≥61 and (1) implies q>p². In the cited notation U=Jp³−Aq and H₀=D²p³−Aλq, resonance makes U=H₀. The same exact identity gives

    Uq²=A(p⁴−1)+C(p−1)(q−1),
    U=H₀>D(D+1)p².

The resulting positive numerator gives

    C>[D(D+1)p²q²−Ap⁴]/(pq)>D²p³≥25·61³=5674525.

Thus C≥1746326 is the sharp normalized lower bound over all resonant strict rational crossings; its sharpness is the rational example above, not a physical existence claim.

## Physical odd cofactor

For an odd physical cofactor M, put g=gcd(σM,2M), A=σM/g and B=2M/g; then g|E and C=E/g. If M is nonsquare then σM and g are even, so B is odd and resonance is impossible. If M is square then σM and g are odd, so B is even. In the D=3 lane, h=M/g=(3p−1)/2 is odd, so p≡1 mod4. Primality of q in (1) excludes p≡1 mod3, and p=3 is already excluded by the mod4 condition; hence p≡5 mod12. The actual cofactor deficiency is 2M−σM=3g, and the squarefree kernel of h divides g. If additionally gcd(N,E)=1, then g=1 and M=h is a deficiency-three square; no such M is asserted to exist.

The universal physical consequence is E=gC≥1746326, so resonance is excluded at actual E=2,6 and 942. At the normalized equality C=1746326, h=43, and M=43g square forces 43|g; hence E≥43·1746326=75092018 in this equality case. This equality-case strengthening is **not** a 75092018 bound for all D≥5.

A tempting unsupported argument would force σ(43²)=3·631 into σ(M) merely from 43²|M in the rational equality case. This is false without the height condition 3|(v₄₃(M)+1): an even exponent may skip the divisor sum of 43². No unconditional exclusion of physical M at arbitrary larger E has been established.

The square condition yields the following stronger but nonsharp universal **physical** cutoff:

    E>5674525.

For D≥5 this follows from C>25·61³ and E≥C. For D=3, physical p≡5 mod12 and strict crossing gives p≥29. At p=29 or41, h=(3p−1)/2 is respectively the prime 43 or61; square M=gh forces g≥h, so E≥75092018 or 301841786. Every later eligible prime has p≥53 and C≥C(53)=10700366>5674525. This improves the cutoff without claiming that either lower bound is attained physically.
