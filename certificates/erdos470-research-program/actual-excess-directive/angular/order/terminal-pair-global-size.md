# An integer obstruction on the prefix that passes every modulus

Use the same F=Ht² and constants C=104σ(F), D=105F as in [the all-moduli proof](terminal-pair-all-moduli.md). For this prefix, with t=1000000000000000079, positive integers r,s cannot satisfy C(r+1)(s+1)=Drs+157. This includes every genuine fresh terminal-prime pair. Terra Existence found this proof. The director independently reconstructed both bounds from the factorization of F.

Write d=D−C>0 and assume r≤s. The equation implies dr−C>0 since s(dr−C)=C(r+1)−157>0. Also (dr−C)(ds−C)=K=C²+(C−157)d. Put R=floor(C/d)+1. Then R≤r≤floor((C+√K)/d), and s≤floor((C(R+1)−157)/(dR−C)); the latter ratio decreases with its argument because K>0. These two inequalities imply

    r+s ≤ 1400951115703358420391129302407.

On the other hand d r s=C(r+s+1)−157 and gcd(C,d)=1. The least nonnegative feasible residue of r+s is

    (157 C⁻¹−1) mod d = 74897803046461003662789858619396986809391316269560216290319202346860043050.

This exceeds the upper bound. Together the two linked proofs exhibit a specific construction with admissible prime pairs modulo every positive integer but no positive integer pair solving the equality.

## A height-independent bound as the repeated prime varies

Terra Existence derived a first fixed-seed bound by rational spacing. The director gives this alternative form. Fix the trap H, put A=104σ(H), B=105H, and consider

    A σ(t^a)(r+1)(s+1) = B t^a r s + 157,

with t an integer prime, any a≥1 and positive integers r≤s. Here σ(t^a) denotes 1+⋯+t^a. More generally the argument works for any integers B>A>157 and geometric sum. Fix T≥2, let U=AT/(T−1), R=floor(A/(B−A))+1, and take T sufficiently large that U<B and (B−U)R−U>0. Such a T exists since (B−A)R>A.

For t≥T write c=Aσ(t^a)/t^a<U. Since t^a times c exceeds 157, the equation implies r>c/(B−c)>A/(B−A), hence r≥R. From the ordered factorization, r≤(c+√(cB))/(B−c)≤2c/(B−c)+1/2 by AM–GM. The second output satisfies s<c(r+1)/((B−c)r−c), whose upper bound increases with c and decreases with r. Therefore put

    r_max = floor(2U/(B−U)+1/2),
    s_max = floor(U(R+1)/((B−U)R−U)).

Finally J=Brs−A(r+1)(s+1) is a positive integer, since Jt^a=A(r+1)(s+1)(1+⋯+t^(a−1))−157>0. Dividing by the strict geometric upper bound gives t−1<A(r+1)(s+1). Thus t<A(r_max+1)(s_max+1)+1 for all heights and gaps with t≥T. With T=10^35 for the trap seed the two terminal bounds are 691748969624276 and 2099257229582019743490907673103. Combining the two t ranges gives t<5.098×10^97 at every height. This is a bound on the repeated prime on one seed. There is no inference about the unrestricted size of an odd weird number.
