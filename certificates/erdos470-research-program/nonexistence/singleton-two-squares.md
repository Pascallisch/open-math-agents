# The remaining singleton and two squares at deficiency five

In the [5→4 terminal](three-base-terminal-exponents.md), take u<v the two squared exterior primes and π the singleton. We have 9|C, C an odd square, 5∤C, C<π,u,v<2C, u≡v≡2 and π≡1 modulo three. Write

    n=(uv)²,     T=(u²+u+1)(v²+v+1),     s=T−n.

The full equation 2Cπn−(2C−5)(π+1)T=4 implies gcd(Cπn,T)=1. At any fixed pair u,v, the unique possible product A=Cπ is the least positive residue of 2n^(−1) modulo T. Indeed the equation gives A n≡2 modulo T and 0<A<2u²<T. If gcd(n,T)>1 the pair cannot occur. Thus each pair of squared primes allows at most one square core and one singleton even if the prime factors of the core and its true divisor sum have not yet been evaluated.

No factorization is needed to recover the candidate. Compute J=(A s+2)/T. It is an integer, and the required equations say J=(5(π+1)−2C)/2. Therefore

    (2J−5)²+40A=(5π+2C)²,
    π=[2J−5+√((2J−5)²+40A)]/10,
    C=[5−2J+√((2J−5)²+40A)]/4.

These equations check the formal target by exact arithmetic. The original σ(C)=2C−5, square, primality, order, and denominator conditions must still be imposed. This gives a logarithmic-in-value arithmetic decision per input pair, with no bound imposed on π or C beyond the necessary inequalities already proved.

## A lower bound on the separation of the two squared primes

Put d=v−u. Both primes are two modulo three and odd, so d≥6. One has the effective inequality

    u < 5d⁴.

This bounds their mutual separation regardless of the position of π. For an indeterminate x put n_x=x²(x+d)² and T_x=(x²+x+1)((x+d)²+x+d+1). Set M=(d⁴+d²+1)² and P=P₃x³+P₂x²+P₁x+P₀ with

    P₃=4(d⁴−3d²−1),
    P₂=2(d+1)(3d⁴+2d³−11d²+2d−5),
    P₁=2(d+1)(d⁵+4d⁴+3d³−12d²+d−6),
    P₀=2(5d⁵+6d⁴−5d³−2d²−3d−4).

Direct polynomial division gives T_x | n_x P−2M over the integer polynomials; M is the resultant of T_x and n_x. Hence M A≡P(u) modulo T. For d≥6 all four coefficients are positive and are respectively bounded above by 4d⁴,10d⁵,5d⁶,12d⁵, while P₃≥3d⁴ and M<2d⁸. Suppose u≥5d⁴. Then d/u≤1/1080, and these bounds give P(u)<5d⁴u³≤u⁴<T and M A<4d⁸u²<u⁴<T. The congruence would be an equality, but P(u)≥3d⁴u³>4d⁸u²>M A. This proves the claim.

## A square-root lower bound on the full diameter

Linear elimination at the singleton improves the [general offset bound](three-base-terminal-exponents.md). Set x=u−π, y=v−π and w=max(π,u,v)−min(π,u,v). Polynomial division in an indeterminate t gives

    [5(t+1)T_t−4]/[2((t+1)T_t−t n_t)]
       = 5(3t+x+y+4)/18 + R(t)/[2((t+1)T_t−t n_t)],

where T_t=((t+x)²+t+x+1)((t+y)²+t+y+1), n_t=(t+x)²(t+y)². The remainder has degree at most three and its coefficient at t^i is O((w+1)^(5−i)). This follows by expansion of the numerator after clearing eighteen: each factor has bounded degree, the total degree in t,x,y is at most five, and the t⁵ and t⁴ coefficients cancel as displayed. At t=π the denominator exceeds 2n>π⁴/8 because u,v>C>π/2. Also w<π and π≫1. The left side is exactly C, hence

    |18C−5(π+u+v+4)| ≪ (w+1)²/π.

The integer on the left is odd and divisible by three, so is at least three in absolute value. Thus w≫√C, independent of the already separate lower bound on v−u. More generally at R balanced bases, if m₂ exponents are at least two, the first two reciprocal-index coefficients give 2R²C=D[Σp_i+R(R+1)/2−m₂]+O_R(D(w+1)²/C) at a fixed signed target and D=d(C). The exact parity above is specific to the displayed terminal.

## Complete allocation of inert factors

With H=Cn put b=d(H)=5T−2Cs. The terminal says b(π+1)=2(H+2) and

    b(πs+T)=5nT+4s.

The director observed that each prime factor of b is one or three modulo eight since H is square and b|H+2. Also b≡2 modulo three, so at least one such factor is 11 or 17 modulo 24. Now 5∤s: otherwise 5|b although H+2 is nonzero modulo five for a unit square H. Consequently gcd(s,5nT+4s)=1. The entire part F of 5nT+4s supported on primes congruent to five or seven modulo eight must divide πs+T, providing the single class π≡−T/s modulo F. The inert part can be one on genuinely prime input pairs obeying the base residues. At u=881,v=947 the factorization is 11·178531·1236287018384830483, all prime and in the split classes. This pair does not assert a terminal; it prevents a universal positive lower bound on the inert part from the two base residues alone. The modular inverse and separation bounds are Team Nonexistence's. Independent review is pending.

The director sharpened the diameter calculation. Put x=min(π,u,v), w=max(π,u,v)−x, P=π+u+v, K=πu²v², Σ=σ(K), s=Σ−K, G=(P+4)s−9Σ. Then 5(w−3)²/[2(x+w)]<F<10w²/(3x) for F=5(P+4)−18C at the 5→4 terminal. Here F≡27 or 63 modulo 90, since σ(K)≡P+3 modulo nine, σ(C)≡4, C square and 5∤C. The [independent coefficient replay](check-singleton-variance.py) gives [positive coefficient minima](singleton-variance.txt) in all twelve bracket polynomials. On every ordering of three integer bases at least two apart one independently has (w−3)²/[2(x+w)]<G/s<2w²/(3x). For true positive excess E and d(C)=D, F=D(P+4)−18C satisfies F+9E/s=DG/s. At E=2, D=5, 9|C and all three bases above three, this gives F>0 and F≡3 or 57 modulo 90 according as C≡4 or 1 modulo five. In the positive-excess case the singleton π must also be 15 modulo sixteen, by comparing v₂(π+1) with 1+v₂(πw₀²+1), hence π≡31 modulo 48. These signed bounds are the director's. Team Nonexistence independently verified all coefficient and modular checks.
