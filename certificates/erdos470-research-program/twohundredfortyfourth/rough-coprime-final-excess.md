# Final-prime filters for rough squarefree coprime inputs

Let N=Hq be odd and squarefree, q the greatest prime, H>1 deficient, and gcd(N,σ(N))=1. Put S=σ(H), δ=2H−S>0, and E=σ(N)−2N=S−δq. Since gcd(H,S)=1, S and δ are even and gcd(S,δ)=2. Hence gcd(E,δ)=2; also gcd(E,N)=1. In particular no odd prime dividing δ may divide a proposed E. If 0<E≤δ, the only terminal prime candidate is q=ceil(S/δ)−1. If 0<E<q, q∤S automatically, although gcd(H,S)=1 still has to be established.

For exact E=2, put d=δ/2. One has d|(H−1) and q=(H−1)/d−1. When k=ω(H)≥2, d is odd and S≡0 mod2^k, yielding dq≡−1 mod2^(k−1). Conversely these equations, together with prime/fresh q and the exact S and δ, produce an odd excess-two weird number. They do not assert that an eligible H exists. The rough independent-support construction does not control these divisibility and primality requirements.

A simple obstruction to one possible refinement: if N has at least three prime factors all 1 mod4, then N≡1 mod4 and σ(N)≡0 mod8, so E≡6 mod8. Thus E=2 or 4 cannot occur in that subfamily. Conversely, if all prime factors exceed 5, exact E=6 would make N weird, since the only divisor ≤6 is 1. This is an exact conditional target, not a claim that any such N exists.
