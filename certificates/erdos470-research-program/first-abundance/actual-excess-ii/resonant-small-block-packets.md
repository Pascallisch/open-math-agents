# Small physical blocks in the D=3 cubic-square resonance

Terra, 2026-12-07. The director supplied the six-row affine identity and the 385/455/715 packets; this note independently verifies them and gives two-prime certificates and γ=1 physical restrictions. The underlying resonance and its conditional square cofactor are in `actual-excess-directive/angular/order/cubic-square-resonance.md`. No claim is made that a physical cofactor exists.

## Director's identity and physical rows

Put h=(3p−1)/2, A=3p−4, q=3p²−4p−8 and C=72p³−p²−297p−228. Suppose actual N=M p³q² has M=γh, σ(M)=γA, gcd(M,pq)=1 and E=γC. For any integers u,v define

    f₀=224−8u,       f₁=296−4u−8v,
    f₂=4v−3u−4,      f₃=72−3v.

The exact symbolic identity is

    C=(A−f₀)+(A−f₁)p+f₂p²+f₃p³+(u+vp)q.                  (1)

Suppose H|h and all six f₀,f₁,f₂,f₃,u,v are actual subset sums of Div(H), using a separate subset for each coefficient. Since γH|M, each chosen γ-scaled subset is physical. In the unit and p rows take all divisors of M except the selected subsets for γf₀ and γf₁; in the p²,p³,q,pq rows take the selected subsets for γf₂,γf₃,γu,γv. The six masks are distinct and proper in N, even if γ shares primes with h. Each complement is well-defined and nonnegative. Their sum is the true E. A digit may be reused in different masks; no coin is reused within a mask.

Independent literal coefficient reconstructions, in order f₀,f₁,f₂,f₃,u,v, are:

| H | (u,v) | Six physical digit subsets |
|---:|:---:|:---|
| 385 | (5,18) | 1+5+11+35+55+77; 55+77; 7+11+35; 7+11; 5; 7+11 |
| 455 | (1,12) | 5+7+13+35+65+91; 5+35+65+91; 1+5+35; 1+35; 1; 5+7 |
| 715 | (0,1) | 5+11+65+143; 1+11+13+55+65+143; 0; 1+13+55; 0; 1 |
| 175 | (6,12) | 1+175; 1+175; 1+25; 1+35; 1+5; 5+7 |
| 3025 | (6,12) | 55+121; 55+121; 1+25; 11+25; 1+5; 1+11 |

For H=175 and 3025 both f₀=f₁=176, f₂=26 and f₃=36. Therefore if h is square, either 5·7|h or 5·11|h is sufficient for this physical same-E repair: square heights supply respectively 175=5²·7 or 3025=5²·11². These two-base conclusions do not require γ=1; they do require h square as stated. The director has a separate finite classification of this affine template; the present check only certifies the displayed positive packets.

## γ=1 physical cofactor restrictions

Now require γ=1, h=m² odd and σ(h)=2h−3=3p−4, with p,q prime and p≥37. Then 3∤hσ(h), h≡1 mod8 forces p≡1 mod16, and q primality forces p≡2 mod3. Hence p≡17 mod48, q≡7 mod16 and E≡10 mod16.

The algebra also gives q+8=pσ(h) and q≡−9 mod h. Thus gcd(h,σ(h))=gcd(h,q)=gcd(h,q+1)=1. Reducing the true E=σ(h)σ(p³)σ(q²)−2hp³q² modulo h, with 3p≡1 mod h, yields

    9E≡−2920 (mod h),     gcd(h,E)=gcd(h,365).              (2)

The prime p does not divide E because C≡−228 mod p and p≥37. Also q∤E: modulo q its value is σ(h)(p+1)(p²+1), and each positive factor is smaller than q>2p². Therefore

    gcd(N,E)=gcd(h,365) ∈ {1,5,73,365}.                     (3)

If 5 or 73 divides h, its exact valuation in E is 1, since h square supplies the corresponding prime square and 2920 has each to height one. In particular 5|h gives p≡17 mod25, E≡20 mod25 and E≡170 mod400. These conclusions use the actual cofactor equation; they are not general facts about formal rational crossings.

Every odd prime divisor ℓ of σ(h) has (6/ℓ)=1: 2m²≡3 mod ℓ, so (2m)²≡6, and neither 2 nor 3 divides σ(h). More generally any divisor of σ(h) coprime to 6 has Jacobi symbol +1 against 6. If 5^(2a)||h then σ(5^(2a))≡6a+1 mod24, which forces a≡0 or 3 mod4. Also 3∤(2a+1) and 5∤(2a+1), since otherwise 31 or 11 respectively divides this output and (6/31)=(6/11)=−1. In particular 5|h forces 5⁶|h. Exact height 6 is locally viable for this test: σ(5⁶)=19531 is prime and (6/19531)=1; no actual h is claimed.

Likewise if 7^(2a)||h, its block sum is 8a+1 mod24. The residue 9 mod24 is divisible by 3 and the residue 17 mod24 has Jacobi (6/·)=−1, so a≡0 mod3: v₇(h) is a positive multiple of 6. These are necessary height conditions; no unlisted prime block is declared viable merely by omission.

Finally, if 5|h and N still missed E, the 175 and 3025 certificates force 7,11∤h. Together with 5⁶|h, the 14 smallest possible input bases are 5,13,17,19,23,29,31,37,41,43,47,53,59,61. Their saturated index product is

    5855632691117327 / 2966529717043200 < 99/50,

but I(h)=2−3/h≥2−3/15625>99/50. Hence ω(h)≥15 in this conditional miss branch. This is a support restriction, not evidence such an h exists.

`resonant-small-block-check.py` verifies (1) symbolically, the five literal packets, displayed modular controls, local residue tests and the exact 14-base product. The full residue/height deductions above are algebraic and do not rely on a numerical census.
