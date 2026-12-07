# Joint odd-part and actual divisor-sum constraints at E2

7 December 2026. Independent continuation of the director's E2 singleton square-cofactor odd-part task. This builds on the verified neighbor calculation in `e2-singleton-oddpart-terra.md` and the deficiency-three character analysis in `e2-deficiency-three-outputs-terra.md`. All assertions concern the same actual N and E=2 unless a control is explicitly labeled. Independent review pending; no rank or size sweep was run.

Let N=qH, q an odd prime, H=z²>1 coprime to q, σ(N)=2N+2, D=2H−σH>0, and q+1=2^v m with m odd. Then D odd, v≥4, and

    D(q+1)=2(H−1),          σH=Dq+2.

The first equation gives 2^(v−1)Dm | z²−1 and hence gcd(z,Dm)=1. The second gives the exact shared-output identity

    gcd(q+1,σH)=gcd(m,D−2).                              (1)

Indeed σH≡2−D mod q+1, and σH is odd. In particular, for D=1 or 3 the outputs q+1 and σH are coprime, and m is also coprime to H. Thus prime factors of m can never be H-inputs; for D=3 they also cannot be H-outputs.

If ℓ|m is prime with ℓ∤D−2, then the true divisor sum satisfies

    (σH/ℓ)=((2−D)/ℓ).                                   (2)

For D=3, every ℓ|m with ℓ≡3 mod4 therefore requires an H-output prime λ, occurring to odd valuation in σH, with (λ/ℓ)=−1. Every such λ also obeys (6/λ)=1. The output donor need not be unique or distinct as ℓ varies. The case ℓ=3 recovers the earlier forced H-block r≡1 mod3 of even exponent 4 mod6: every r≡2 mod3 has geometric sum 1 mod3, whereas σH≡−1 mod3.

These conditions tie the odd part to the *actual* divisor sum, unlike the neighbor bounds alone. They neither bound D and m jointly nor rule out arbitrary shared donors. When ℓ|D−2, (2) cannot be used as a nonzero Legendre symbol; (1) describes precisely that exceptional overlap.

## A physical all-small near-miss

The following actual input tests the surrounding primitive geometry:

    H=3²·5²·13²=38025=195²,  σH=73749, D=2301,
    q=31,  m=1,  N=1178775,  E=2418,  gcd(N,E)=1209.

Its maximal prime deletions by 3,5,13,31 have positive deficiencies 59706,14742,806,2301, respectively, so N is strictly primitive abundant. Its full blocks 9,25,169,31 are all below √N, and q≡15 mod16. It passes the coarse E2 neighbor bounds H≤(2Dm+1)² and q≤8Dm²+8m−1, despite m=1. But it is not an E2 input and is not globally coprime: its exact defect from the E2 neighbor identity is

    2(H−1)−D(q+1)=2416=E−2.

The example shows that actual square-cofactor divisor sums, primitive abundance, all-small geometry, q≡15 mod16, and the coarse D–m inequalities do not by themselves force m>1 in this example or produce E2; a single example says nothing about asymptotic growth. It is not an infinite family and cannot serve as an E2 counterexample; (1) holds coincidentally here because m=1, while the exact excess equation fails. The exact excess, the gcd restriction, and the donor conditions remain essential unresolved inputs.

## Prime-power obstruction for the joint parameter

The product Dm is neither 1 nor an odd prime power p^h with h≥2. Thus every actual E2 singleton square-cofactor input has Dm either a single odd prime or divisible by at least two distinct odd primes. This is a rank-independent restriction on joint growth, although it does not bound D or m.

The coprime consecutive half-neighbors from `e2-singleton-oddpart-terra.md` have product 2^(v−3)Dm. If Dm=1, their odd member is 1 and the even member must be 2, so z=3 and H=9, whose actual deficiency is 5. If Dm=p^h, its odd member is p^h and the even member is 2^s, s=v−3≥1. For h≥2, the only possible solution of |p^h−2^s|=1 is (p,h,s)=(3,2,3): if h is odd, both p^h±1 have a nontrivial odd factor; if h is even, p^h+1≡2 mod8, and p^h−1 is the product of neighboring even powers of 2, necessarily 2·4. This leaves z=17, H=289, with σ(H)=307 and actual deficiency 271, incompatible with D|Dm=9.

Consequently, for prime deficiency D=p, oddpart(q+1)=p^k is impossible for every k≥1. The D=3 case in particular rules out the entire unbounded family oddpart(q+1)=3^k, not merely Mersenne q. These are exact arithmetic exclusions; cases where Dm has multiple distinct prime factors remain open.

The remaining case Dm=p with m>1 is also impossible. It requires D=1,m=p and odd/even half-neighbors p and e=2^s=p±1. The exact relation gives q=8pe−1. If p≠3, then e=p+1 forces p≡1 mod3, while e=p−1 forces p≡2 mod3; in either case q≡0 mod3 and q>3. If p=3, e=2 or4 gives z=5 or7, but H=25 or49 has actual deficiency 19 or41, not 1. Therefore, **if m>1, Dm has at least two distinct prime divisors**. If m=1 and Dm is prime, the restricted Fermat-prime family in `e2-singleton-oddpart-terra.md` remains the only possible one-prime-support case. This strengthens the joint-support obstruction but does not rule out multiple-prime support or bound its size.
