# Audit: last outlier and C231 cyclotomic restriction

## Last outlier

Under the hypotheses and notation of `last-outlier-high-excess.md`, the partial-fold argument there proves qg>W−2g+1 when E≥g. Here S=s(M), W=σ(B)S, g=5Y³. Its prior bounds include Y≥10, S≥M/(2Y), M≥g and S≥4g. The last inequality gives q>W/(2g). Also σ(M)=M+S≤(2Y+1)S, so

    W²/σ(MB)=σ(B)S²/σ(M)≥S/(2Y+1)≥M/[2Y(2Y+1)].

The density hypothesis yields M≥Y^(100Y^(3/4))>8Y(2Y+1)g², so W²>4g²σ(MB), and hence q²>σ(MB). The size estimate is essential: the abstract existence of a fold by itself does not supply this conclusion.

Put H=MB, D=2H−σ(H)>0 (strict primitivity), δ=2(Hq^(a−1))−σ(Hq^(a−1))>0, and k=(q−1)D−σ(H). The identity (q−1)δ=q^(a−1)k+σ(H) is exact. Since abundance also gives E=σ(H)−qδ>0, (q−1)δ<σ(H), so k is a negative integer. If a≥3, q^(a−1)≥q²>σ(H), making the right-hand side negative, a contradiction. Thus a≤2. If a=2, δ=qD−σ(H)>0 and k=δ−D<0, so q=floor(σ(H)/D)+1 and 0<δ<D. Equality E=g and the +1 in the folding overlap are handled by the strict displayed outlier inequality. Neither conclusion addresses the E<g branch or multiple unfolded exterior blocks.

The direct local antecedent is `last-outlier-high-excess.md`, which already derives the key overlap inequality and the same deletion identity, and `../window-escape-tail/dense-dyadic-divisors.md` for the shell/fold. This audit makes no external priority claim.

## C231/E6 cyclotomic character

Assume 64σ(t)=77t+1 and t=Kx² with K squarefree and gcd(K,77)=1; let L be an odd prime dividing 77K and C=77K/L. Then gcd(L,C)=1. For every odd prime ℓ|σ(t), the equation gives ℓ∤77t and (−77K/ℓ)=1. If q^a exactly divides t, q≡1 mod L and q≡−1 mod 4C, and v is any odd prime dividing a+1, the odd geometric sum H=Φ_v(q)=1+q+⋯+q^(v−1) divides σ(t). Hence every prime factor of H splits and (−77K/H)=1. The congruences H≡1 mod 4C and H≡v mod L, together with quadratic reciprocity, yield

    1=(−LC/H)=(H/L)=(v/L).

In particular v≠L and v is a nonzero quadratic residue modulo L. The nonzero condition is automatic from the equation: H cannot contain L. No claim is made about the prime 2 dividing a+1. If K shares 7 or 11 then 77K need not be squarefree and the displayed coprimality of L and C fails; in fact the two input congruences are incompatible when L|C. The standard C231 coprimality scope avoids this issue.

The close prior project antecedent is `sparse-231-kernel-characters.md` for the split output primes, and `../nonexistence/exact-two-hyperperfect.md` for applying output splitting to odd geometric divisor sums and restrictions on prime factors of exponent-plus-one. The present input-progression character is a specialization of that mechanism; no independent external priority assertion is supported here.
