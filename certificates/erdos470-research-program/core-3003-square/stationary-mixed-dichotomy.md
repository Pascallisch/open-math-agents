# The offset at the mixed stationary endpoint

Let v≥11011 be odd and let p,q,u be odd positive integers with u≥3 and p>u. Suppose an integer j with 1≤j≤u satisfies

    (p−u−1)(p²+p+1)(q+1)−(p−u)p²q = pv−j.             (1)

For p>3v³ one has u>v and p<u³. In addition one of the following holds.

* If p≥u³/(2u−1), then p≡2 modulo u and p=u²(r+2−v)+(4−v)u+2, where r=u+1−j.
* Otherwise p<u³/(2u−1). This inequality implies u>sqrt(p) and becomes u²>2p−p/u on rearranging.

These are integer consequences of (1), with no primality or rank condition. At the stationary weird-number application take v=W₀/819, W=819w, p=2w+u and N=Wp²q. Identity (1) then follows from **both** the true stationary equation σ(W)=2W−819 and the terminal additive restriction E(N)=819(pv−j). Any actual prefix carrying 15 anchored bases greater than s(W₀)−13 has w≥v(s(W₀)−13)¹⁵ and therefore p>3v³. Arbitrary multiplicities and additional primes in W are allowed. [Stationary additive theorem](core-410-cardinality.md)

The two exponents describe the two terminal blocks after W. Additional absorbed bases of W can exceed 18,034,354. In the stricter class with exactly two primes above that absolute floor, all the earlier fresh bases belong to a fixed finite palette. The dichotomy still holds there, while the unbounded-palette all-modulus examples address the broader two-terminal situation.

## Dividing the two exact relations

Put c=u+1, g=p−c, D=up+c, r=c−j and t=gp−uq. Expanding (1) gives t(p+1)=pv−j+q−g. Substituting uq=gp−t yields

    Dt = p²+(uv−2u−1)p+ur.

Since up≡−c modulo D, multiplication by u² shows that D divides

    M = u³(r+2−v)+(4−v)u²+3u+1.

Both M and D are congruent to one modulo u. In particular M is nonzero, and M/D=1+uh for an integer h. Direct expansion gives

    hD = u²(r+2−v)+(4−v)u+2−p,
    ut = p+u(v−2)−2+h.

Because gp and uq are odd, t is even. Inserting the parities of p,u,v in the second identity shows h is even.

Since 1≤r≤u, elementary absolute values give

    p < u²(u+v+2)+u(v+4)+4.

Indeed up<D≤|M|. If u≤v, the displayed bound is at most 2v³+3v²+4v+4<3v³, contradicting the height assumption.

At u>v the same bounds sharpen to |M|<u⁴. The maximum occurs at r=u and is less than u⁴ since v≥5. The minimum exceeds −u⁴ because u(u+3−v)>v−4. Therefore up<D≤|M|<u⁴. If h≠0 then |M/D|=|1+uh|≥2u−1, so p<u³/(2u−1). Otherwise h=0 and the two exact relations above give the first alternative.

## Divisors available for the offset

When p=2w+u and h=0, oddness of u gives u|w−1. Thus a fixed W has at most as many offsets in this entire band as w−1 has divisors. When w=vz², every prime ℓ|u satisfies vz²≡1 modulo ℓ. For the stationary 3003² family the square class of v is 91, since v=11011 times an odd square and 11011=7·11²·13. Hence every prime factor of an h=0 offset splits in Q(√91). This holds across all ranks and prime heights.

## Prime controls and exact stationarity

Team Existence independently constructed polynomial inputs with h=0. Its saved example uses five distinct genuine primes above 3003² in z, and the terminal values p,q are primes of 211 and 351 digits. I verified both original elliptic-curve certificates in separate standard-library Python code. The replay checks the nonsingular curves, an affine finite point of the asserted large prime order on every certificate node, the Hasse bound and all terminal 64-bit primes. An additional seven-node certificate verifies the largest factor of z. The remaining factors of z fit in 64 bits. [Team Existence's integer data](cofactor-stationary-mixed.json) · [Original two certificates](cofactor-stationary-mixed-primecards.gp.dat) · [Additional input certificate](stationary-mixed-input-prime.ecpp)

The replay recovers h=0, p≡2 modulo u, u|w−1 and floor(1000p/u³)=486. The earlier core's open gap survives because all five input primes exceed 3003². The positive expression in (1) is the excess calculated with σ(W) replaced by 2W−819. Computing the actual divisor sum from all five proven primes gives the positive, 207-digit discrepancy 2w−(2v−1)σ(z²)−1. Multiplying that discrepancy by 819(p²+p+1)(q+1) and subtracting it from the formal excess gives a negative integer. The true product is deficient. This checks the arithmetic endpoint and its prime outputs while locating the remaining obstruction in the exact stationary equation. [Standalone replay](check-stationary-mixed-dichotomy.py) · [Receipt](stationary-mixed-dichotomy.txt)

## A second division pushes the offset to p^(3/5)

At actual anchored size one has p>1728v³. The preceding p<u³ therefore gives u>12v and in particular u>15625. Also p/u>s₀=819(v−1) by stationary separation. Under just these two inequalities and u>15625 we prove that h≠0 implies p≤u^(5/3). Thus throughout p^(1/3)<u<p^(3/5) the offset divides w−1 and has the split-prime restriction above.

For nonzero even h put a=h−1. Set Ψ(h)=a(a²+1−v). The determinant identity for h gives

    (uh+1)p=u²(r+2−v)+(4−v)u+2−hc.

Multiplying by h² and using uh≡−1 modulo uh+1 gives uh+1 | r−Ψ(h). Write r=Ψ(h)+k(uh+1) for an integer k. Cancelling this same factor yields

    p=ku²+u(h²−3h+4−v)+2−h.

If k=0 put b=a²+1−v. Then r=ab>0 and p=u(b−a+1)+1−a. A negative a would require b<0, |a|<sqrt(v), and p/u<2sqrt(v)+2<s₀, a contradiction. Hence both are positive. The inequalities b≤a² and ab≤u give b^(3/2)≤u. Thus p≤ub≤u^(5/3).

If k≠0 then |h|>sqrt(u)/4. Indeed otherwise |a|≤1.5|h| and |a²+1−v|≤(2.25/16+1/12)u. Consequently |r−Ψ|≤u+0.34u|h|<|uh+1|, since |h|≥2 and u>15625. This contradicts the nonzero division. On the other hand |h|<u²/p+1/u by |M|<u⁴. Hence p<5u^(3/2)<u^(5/3) in this case. In particular all u with p≥5u^(3/2) outside the h=0 band satisfy the explicit k=0 formulas.

For k=0 those formulas give t=a(a−1), m=a²−a+2−v, and

    p=um+1−a,       q=um(m−1)+(1−2a)m+a−1.

They are compatible with genuine prime outputs and inherited gap in the h≠0 branch. Choose v=11011, a=5453 and the prime z=349952920235333. The congruence v z²+(a−1)/2≡0 modulo (m−1)/2 gives u=90749767685608562545217685 and w=vz². Then p=2696969386157376411315000440435243 and q=80150548156986985594262024079021059837887 are primes, q>pV, z≡1 modulo 22021, and every (1) and offset condition holds. Here h=5454 and k=0. Since z>V, the true W=Vz² has the genuine inherited gap. Its stationary discrepancy is (z+1)(z−22022)>0 and the actual candidate is deficient. This one-prime cofactor is a control for the mixed endpoint equations. [Two new prime certificates](stationary-mixed-second-division.ecpp) · [Independent checker and receipt](stationary-mixed-dichotomy.txt)

## Signs and a finite positive definite equation

At the anchored scale every h≠0 is positive and k≤0. Indeed if k≥1 and h≥2 then r≥uh+1−(h−1)v>u, since Ψ≥−(h−1)v. If k≥1 and h≤−2, then r≤(1−h)v+uh+1<0. Write d=−k≥0. The identities above give

    h(p+h−2)=u(r+d+2−v).

If h≤−2, then p+h−2>p−u−2>u(s₀−2), while the right side when negative has absolute value at most uv. This is impossible. For a=h−1>0 and d>0 the stationary square class w=vz² therefore imposes the positive definite equation

    (2du−A)²+8dv z²=A²+4d(1−a),      A=a²−a+1−v.

At each fixed h all d>0 cases form a finite explicit list. First r=Ψ(h)−d(uh+1)>0 bounds d, and the displayed equation bounds u and z. The d=0 branch gives the preceding linear expressions for p and q in u. In particular every nonzero h satisfies (h−1)(h−2)>s₀+v−2 because p/u≤a²−a+2−v.

## Every genuine mixed endpoint has Q greater than pW₀

Here the lower separation q>p s₀+σ(W)−2L+1 from the actual divisor sums is required. It implies q>p(W₀−1/2), since σ(W)=γ(p−u−1), W₀=s₀+γ and p>2γu+2γ+4L at the standing scale. The mixed identity gives

    q=p(t−v+1)+(t−r).

The coefficient t−v+1 is even. Also t=(pv−j+q−g)/(p+1)<v+q/p<v+p/3 and r≤u, giving |t−r|<p/2 at this scale. If t−v+1≤W₀−1 the previous lower bound on q is impossible. As W₀ is odd, necessarily t−v+1≥W₀+1 and q≥p(W₀+1)−u>pW₀. This argument applies in both divisions. Thus the genuine target E=pW₀−γj is below q and p² in every odd weird mixed endpoint; only the 1 and p rows can contribute. Conversely the exact arithmetic, actual stationarity, the inherited gap and fresh prime outputs with q>pW₀ give a weird number at this shape, since the only two eligible rows miss that target.
