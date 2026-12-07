# Small-residue prefix family and shifted equation

Internal existence-lead construction, 7 December 2026; independent review and Dot approval remain outstanding. This is a different admissible prefix, not the earlier 668-digit norm prefix. It produces forced-divisor rows and a separate shifted target, not an E942 solution.

Let G=317^4·631, B=104 sigma(G)=665824307482048 and C=105G=669045581961855. Then gcd(B,C)=gcd(B,157)=gcd(C,158)=1 and C>B. Choose a positive integer r with C r=1 mod B and put s=C r-158. Whenever s is prime, define G'=G s. Because gcd(s,C)=gcd(s,B)=gcd(s+1,C)=1, the forced modulus B'=104 sigma(G')=B(s+1) is coprime to C'=105G'=Cs. The identity

    C' r+157 = (s+1)(C r-1)

makes r a root of C' x+157=0 mod B'. For s>0, r<B', so r is its least positive residue. Its relative size satisfies r/B'=r/[B(Cr-157)]<2/(BC), provided Cr>314. The formal cofactor is k=(Cr-1)/B. The desired equality for Q=G' r still requires sigma(r)=k and gcd(r,Gs)=1; the congruence alone gives neither.

There are infinitely many prime s in this symbolic family. Take r in the inverse-C class mod B and add finitely many congruences to keep it coprime to G and to primes at most 942, while also preventing s from being divisible by those primes. At a prime dividing B, r is already nonzero and s=-157 mod that prime. At a prime dividing C, s=-158 is nonzero, and r can be chosen nonzero. Any remaining prime has at least one nonzero choice for r avoiding the single residue that makes s zero; 2 divides B. These choices form a CRT progression, and s=Cr-158 is a primitive linear progression, so Dirichlet gives infinitely many prime s. Since B is divisible by 79 and 2, r is coprime to 158; gcd(r,s)=gcd(r,158)=1. No claim is made that the complementary r has the required divisor sum.

## Exact reduction

Put T=G r, so s=105T-158. Since T is odd and its support excludes 79, gcd(T,s)=gcd(T,158)=1. Direct factorization gives

    104 sigma(Ts)-105Ts-157
      =(105T-157)[104 sigma(T)-105T+1].

Thus this construction yields the exact E942 target precisely when

    105T-104 sigma(T)=1

and s is prime. This is an explicit shifted-divisor-sum target, not an assertion that a prime extension automatically works. With T=G U and U supported only on new primes >942, the shift forces U=15 mod 104 and sigma(U)=83 mod 105. It also requires at least five distinct new prime bases: the four largest possible saturated multipliers are bounded by (947/946)^4, and C·946^4-B·947^4=321537171572976370847792>946^4. Thus the shifted difference is strictly greater than 1, rather than merely positive. Five or more bases remain open.

## Certified explicit row control

Take r=2901850308336319 and s=1941470128307060917081169111587. The standalone replay verifies primality by complete n-1 certificates, reconstructs all factors and divisor sums and checks that the least residue is r. It finds

    B'=1292678003677131710732515987430029177418772224,
    k=2915889531953453,  sigma(r)=2901850308336320,
    k-sigma(r)=14039223617133.

The actual same Q is deficient: F=B'(sigma(r)-k)<-157 and E(315Q)=942+6F<0. For one new prime U=r in the shifted problem, the equation would require (C-B)r=B+1, whose rational solution lies strictly between 206 and 207. Thus this explicit control is not a solution. Exact Q, N, sigma(Q), F and E are preserved in `terra-small-residue-replay.out`.
