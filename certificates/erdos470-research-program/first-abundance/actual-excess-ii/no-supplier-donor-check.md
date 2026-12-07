# Physical no-supplier check against the 157 donor branch

Nonexistence II, 7 December 2026. This reconstructs and applies Nonexistence I's `normalized-signed-obstruction-terra.md`; the core result and priority are I's. The earlier `actual-reserve-complement.md` is unchanged.

Let N=KT with gcd(K,T)=1, K deficient, D=2K−σ(K)|K, S=σ(K)/D, actual E=De>0, and suppose every Dj, 0≤j≤S, is represented by distinct divisors of K. Let p be an exterior prime with p|T and p<T. If p|e and e≤pS, the available subset summing to D(e/p), multiplied by p, consists of distinct proper divisors of N summing to the same E. Thus an actual miss has p∤e at every exterior p satisfying e≤pS. If q=P⁻(T) and e≤qS, the actual miss has gcd(T,e)=1. Since e=Sσ(T)−(S+1)T and gcd(D,T)=1, this implies

    gcd(T,S)=gcd(T,σ(T))=gcd(T,σ(K))=1.

Thus no exterior prime is supplied by any full divisor-sum block of K or T. The implication works at arbitrary rank and heights. For an actual miss under the stated core hypotheses, T cannot be prime: the complete row gives e>S, whereas T prime gives e=S−T<S. The oddness is not needed for the elementary p-row construction itself.

The threshold is physical and the boundary is included. For N=20, K=1, D=S=1, T=20 and q=2, the actual E=e=2=qS, gcd(T,e)=2, and the proper divisor 2 represents E. This primitive abundant even input tests equality; it is not weird. The even weird 70 has K=1, e=4>qS=2, so the coprimality conclusion does not apply. Neither control is an odd weird candidate.

## The present first-variance donor branch

In `arbitrary-safe-suppliers.md`, distinguish its core prime q₀ from the least exterior prime p. With the inherited j=1 formulas, v<0, t=2−3v≥5, L=a+3−2v+75q₀C>0, and L≤A/6,

    p=6A−L+75q₀C>5A>S=2A−1,
    w=z−p=2(a+t),
    18A=6(a+t)²+2t²−3t−5,  hence w²<12A.

For A≥1, sqrt(12A)+1<5A, so z+1=p+w+1<2p. The displayed inequality for p and the unitary split imply every exterior prime exceeds S and is coprime to D. Therefore no exterior prime divides σ(K)=DS, already without normalized core completeness or a miss. For the singleton exteriors p<u<z, oddness and z+1<2p imply that none of p,u,z divides any of p+1,u+1,z+1: a larger prime exceeds the smaller plus one, while a smaller prime has no positive multiple in the interval between itself and twice itself. Thus gcd(T,σ(T))=1 as well. These are direct arithmetic consequences of this narrow first-variance branch, not new restrictions from the gcd lemma.

The lemma's small-excess premise does hold here if the normalized core is complete: C≤A/(450q₀), so e=S+C<3S≤pS. Its actual-E closure is therefore valid, but its no-supplier conclusion is already implied by the tighter geometry above. In particular, applying it to F=σ(157^k) from `a-only-prime-output-packet.md` forbids exterior factors of F, but that exclusion is already automatic here. It does not force the packet G=F/gcd(F,S) to contain a new prime, prevent absorption into S, or remove the moving-cutoff obstruction. Outside this branch, e≤qS can supply the same no-supplier condition without clustered exteriors, a bound on rank, or these size inequalities.

No unrestricted nonexistence claim follows. The normalized-row hypothesis must be retained for the physical small-excess closure; the final size argument is independent of it.
