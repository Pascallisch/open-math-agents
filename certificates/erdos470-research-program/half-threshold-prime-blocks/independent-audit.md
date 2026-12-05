# Singleton half-threshold and almost-perfect obstruction

Independent audit of the director's reduction. Let N=ypq^b be strictly primitive odd abundant, with p,q distinct primes, gcd(y,pq)=1, and y>1. Write σ(y)/y=u/v in lowest terms and α=2p/(p+1). If q≥αv², then y is a square with g=2y−σ(y)>0 dividing y, p=2v+1, v=y/g odd, b=1 and

    q=pv−1−d,  E(N)=2gd,  d odd, 1≤d≤2v−3.

Proof: write p=2w−1, α=2−1/w, β=u/v=2−k/v. From deficient yp and abundant ypq^b, 0<α−β<α/q≤1/v². Thus m=wk−v is a positive integer with mv<w. Since y>1, β>1 and its reduced denominator v>1. Since mv<w, v<w; if k≥2 then m=wk−v>w, impossible. Hence k=1, m=w−v and v(w−v)<w forces v=w−1. (For 2≤v≤w−2 the product is at least 2(w−2)≥w.) Thus β=2−1/v and g=y/v. Since y is odd, v is odd, g is odd and σ(y)=2y−g is odd; therefore y is a square and p≡3 mod4.

Abundance even with an infinite q-block gives q<α/(α−β)=pv. As p,v,q are odd, q≤pv−2. Direct calculation shows E(ypq)=2g(pv−q−1)>0, so strict primitivity forces b=1. The threshold yields q>pv−2v+1; with odd q this gives d≤2v−3. Since y=1 yields a deficient product pq, that case contributes no primitive abundant N.

For the special g=d=1 case, an odd almost-perfect y>1 with both p=2y+1 and q=yp−2 prime would give a genuine odd weird N=ypq. Indeed σ(yp)=2yp−2 and E(ypq)=2. The divisors of odd N are odd, so 2 cannot be a sum of distinct proper divisors. Freshness is immediate from gcd(y,yp−2)=1 and q≡−2 mod p. Such N is strictly primitive: adding a prime factor to a nondeficient proper divisor yields excess at least the sum of divisors of a positive cofactor, which is at least 3 here.

Primality of p forces 3|y (else y is 1 mod 3). Consequently y≡9 (mod 24), p≡19 (mod 48), q≡1 (mod 24). These are restrictions, not a contradiction. For y=h², q=2h⁴+h²−2, so q primality excludes h≡±2 mod17 unless q=17. The square y=441, with p=883 and q=389401 both prime by trial division, satisfies the displayed prime formulas but has σ(y)=741 rather than 881. Thus primality, square shape and the simple residue constraints do not enforce the almost-perfect equation. No nontrivial odd almost-perfect y is asserted to exist.

## General p-exponent: director's determinant branch

For a≥2 put S=σ(p^a), α=2p^a/S, β=u/v=σ(y)/y=2−h/v, m=ph−2v. The same strict-primitivity estimate gives 0<α−β<α/q≤1/v². Since α=2(p−1)/p+2/(pS), m>0 yields mv<p. Since v>1 is odd, the inequality yields h=1 and v=(p−1)/2: h≥2 would give mv≥2v(p−v)≥2(p−1)>p, while 3≤v≤(p−3)/2 gives v(p−2v)≥p by concavity (the interval requires p≥11). the case m=0 would force p|v|y, impossible.

For m=−k<0, positivity gives 2v>kS. The reduced denominator of α is S/gcd(S,2), since gcd(p,S)=1; the strict 1/v² bound between distinct rationals gives v<S/gcd(S,2). Hence a is even, S odd, and k=1. Put t=2v−S>0. Then t is a multiple of p and tv<pS. As v>S/2, t≥2p would violate this, so t=p. It follows that

    v=(S+p)/2, h=σ(p^(a−1))+1, u=p^a+p−1, 2v−ph=1.

Thus gcd(u,v)=1 automatically. Since v|y is odd, examination mod 4 forces p≡1 mod4 and a≡0 mod4. Since u is odd, σ(y) is odd and y is a square. A formal control is p=5,a=4, S=781, v=393=3·131, u=629=17·37, h=157. This satisfies these arithmetic constraints but does not assert existence of y with σ(y)/y=629/393.

Let g=y/v and H=yp^a. The determinant identity 2p^a v−Su=1 gives 2H−σ(H)=g|H. Writing V=H/g, saturated abundance yields q<2V, so q≤2V−1 and Hq is already nondeficient. Therefore b=1 by strict primitivity.

In the m>0 branch y itself is deficient-perfect. By the U₃ argument of single-block-escape-finite.md, a≥3 implies yp³q is abundant; hence b=1. For a=2 the saturated q bound is U₂=p²−3p+6−12/(p+2). When p=7, floor U₂=32 is even; for p≥11, floor U₂=p²−3p+5 is a composite multiple of 3. Thus any prime q<U₂ satisfies q<U₂−1 and yp²q is abundant, again forcing b=1. Together with the singleton result, every half-threshold candidate has b=1 and has a deficient-perfect proper divisor. In particular a repeated exterior q necessarily obeys q<αv². These deductions use strict primitivity, not merely abundance.
