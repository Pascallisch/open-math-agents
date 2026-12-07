# Independent audit of director's full-filter prime-height construction

Internal audit, 2026-12-07; attribution for the construction and strengthening belongs to the director. No witness to F=0 or Dot approval is claimed. This note confirms a family of controls with F divisible by any prescribed modulus, not equality.

Set G=317⁴·631, r=953, a=104 sigma(G) sigma(r²), b=105G r². Exact factorizations are

    a=2⁶·11·13·79·181·311·5023·2961121,
    b=3·5·7·317⁴·631·953².

Thus gcd(a,b)=1, 157 does not divide ab, gcd(b,176)=1, and (a,b)=(2,15) mod 19.

For a prescribed M, put J=lcm(19ab,157,M). Select distinct primes u_i=1 mod J and a prime L=1 mod J larger than all u_i and all fixed forbidden input/filter primes. Let W=product u_i^(L−1). Then W=sigma(W)=1 mod J. For any input or filter prime q<L, sigma(u_i^(L−1)) is not divisible by q: it is 1 if q divides u_i, it is L if u_i=1 mod q, and otherwise q dividing it would force ord_q(u_i)=L, contradicting ord_q(u_i)<=q−1<L. Hence the W outputs avoid each other's bases and the fixed forbidden primes.

Write A=a sigma(W), B=bW, δ=B−A and F=A(t+1)(s+1)−Bts−157. At each odd prime ell dividing J, choose t in a unit class so d=Bt−A(t+1) and n=A(t+1)−157 are units, and put s=n/d mod the entire relevant ell power. At ell|a the coupled k=19 class gives d=19, n=−157; at ell|b it gives d=19, n=−176; at ell=19 the class t=13 gives (d,n,s)=(15,4,18). At ell=157 exclude t=0,−1 and the d root. For any other ell, at most 0 and two linear roots are forbidden; ell>=5, because 3 divides b. At 2, d and n are odd, yielding an odd s at any prescribed 2-power. These unit classes lift, and CRT and Dirichlet give prime t. Select t above all prior outputs and t=1 mod every u_i; select s above all prior outputs and s=1 mod each u_i and t. The additional moduli are coprime to J and each other. These conditions prove gcd(Q,sigma(Q))=gcd(sigma(Q),105·157)=1 for Q=G W r² t s, as well as F=0 mod M and the coupled k=19 prefix residues.

The prime inputs can be chosen in arbitrarily large number with saturated product product u/(u−1) as close as desired to b/a on either side. This follows from divergence of reciprocal primes in the fixed unit class 1 mod J, by taking sufficiently small factors and a finite greedy product, then adding large primes as needed for rank. Choose L sufficiently large to preserve the chosen side for the finite actual indices sigma(u^(L−1))/u^(L−1). Prime t,s may then be taken arbitrarily large in their CRT classes, and F/(Bts) tends to (A−B)/B. Thus the actual residual can have either sign and arbitrarily small relative magnitude, while satisfying both gcd filters and any prescribed F=0 mod M. The A<B case has deficient prefix; the A>B case has abundant prefix.

An independent conditional numeric replay with W=1, M=25197863961600 and

    t=9307658458038924387820004457185320178449213,
    s=227704628586320410453580678883444150925196301180612747679060627385091794272277046031963780351921

gives F mod M=0, F<0, gcd(Q,sigma(Q))=gcd(sigma(Q),105·157)=1, and k=19 mod ab. Both t and s pass SymPy probable-prime tests; no primality certificates are claimed for this control. The proof above invokes Dirichlet for actual primes, independently of the numerical control.
