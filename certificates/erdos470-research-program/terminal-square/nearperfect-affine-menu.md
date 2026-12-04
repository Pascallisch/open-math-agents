# A realized midpoint in a terminal prime square

Let h be odd and deficient, p a fresh odd prime, d=2h−σ(h)>0 and 0<T=2h−dp<d. Write θ=T/d=u/v in lowest terms. The claim concerns positive excess at hp². At any v odd and u odd, h must be square. Indeed d/v divides both d and 2h and 2h=(d/v)(vp+u), with vp+u even. This forces d/v odd, then σ(h) odd. At θ=1/2, h is nonsquare.

Let w=gcd(h,d) and a=gcd(d,2h)/w. Then a=1 when u,v both odd and a=2 otherwise: gcd(T,d)=d/v, and if vp+u is odd d/v has exactly one factor of two. Thus d=avw, T=auw, 2h=aw(vp+u). In particular w|h,σ(h).

For any nonnegative b<T in the h-divisor subset sums, set R=1−θ+b/d. If B tiles the h divisor exponent box (v_l(B)+1 divides v_l(h)+1 for every l|B), put

    A=θRσ(B),      C=A+2(1−θ)RB.

When both digits are divisor subset sums of B, use A on every ordinary row and C on the top row. Their subtotal is Aσ(h)/σ(B)+(C−A)h/B=Rdp. The h-complement plus p times the representation of b then sums to T(p+1)−d, the exact excess of hp². These are disjoint proper-divisor selections. A representation at hp² scales to all hp^e, e≥2.

## Explicit nonvacuous midpoint theorem

If θ=1/2 and 3|(v_3(h)+1), 3|(v_7(h)+1), 2|(v_13(h)+1), all hp^e, e≥2, are semiperfect whenever hp² is abundant. Set B=5733=3²7²·13, σ(B)=10374, so 13|gcd(B,σ(B))|w. Take b=w+w/13, using distinct divisors of h. At this slope d=4w and T=2w, so R=10/13. The A,C digits are

    3990 = 1911+819+441+273+147+117+91+63+49+39+21+9+7+3,
    8400 = 5733+819+637+441+273+147+117+91+49+39+21+13+9+7+3+1.

At h=693693=B·11² and p=181, one has w=1911, d=7644, T=3822 and b=2058. The three ordinary-coordinate weights are 1,11,121. The target multiple is 5880·181=3990(1+11)+8400·121. The omitted sum is

    687960 = (10374−3990)(1+11)+(10374−8400)121+181(1911+147).

Here N=22726076373 is actually primitive abundant. Its single-deletion deficiencies are 1165228134, 113818614, 31005702, 249687963 and 3822 at primes 3,7,11,13 and 181 respectively. The [earlier 2/3 example](terminal-norm.md) is also genuinely primitive. The 495 core in that source is incompatible with the 1/3 fraction and square h.
