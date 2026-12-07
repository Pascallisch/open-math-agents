# When complete normalized cores cannot occur

7 December 2026. The director supplied the core-gap and gcd-three observations, which are independently reconstructed below. The rank-free row and valuation identities have antecedents in `actual-excess-directive/height-bridge/result.md`. The cited low-rank classification is summarized with primary sources in `literature/deficient-perfect-low-rank-largest-block.md`. No finite rank escalation was run. The conclusions concern a proposed core of the same N and its actual E; none settles the existence of an odd weird number.

## Complete common-divisor rows force the deficiency itself

Let K>1 be odd and deficient, D=2K−σ(K)>0, and let h be any positive common divisor of K and σ(K). Suppose subset sums of the full divisors of K contain every hj for 0≤j≤σ(K)/h. Then

    h=D, and in particular D|K.                                (1)

Indeed h|D. The proper divisors of K total σ(K)−K=K−D. A subset avoiding the divisor K has sum at most K−D; a subset using K has sum at least K. If D>h, the required multiple K−h lies strictly between those endpoints and is absent. Hence D≤h, and since D is a positive multiple of h, D=h. The converse is false without the separately assumed physical coverage. This proof applies to any deficient K, whether or not it is a divisor of a candidate N.

Thus switching from the deficiency to any common divisor of K and σ(K) does **not** enlarge the class when a full normalized row is demanded. It can still be useful to work with gapped rows or partial physical coverage, but the full-row proof cannot be silently transferred to them. Our earlier algebraic h-row extension is valid, yet its complete-row hypotheses collapse to the d=1 case by (1).

## Same-E coprimality and a forced digit

Let N=KT be odd abundant with gcd(K,T)=1 and actual E=σ(N)−2N. If h divides K and σ(K), then h|gcd(N,σ(N))=gcd(N,E). If additionally K>1 has a complete h-row, (1) holds and K is square: D|K makes D odd and σ(K)=2K−D odd. Also h>1, because a complete 1-row would represent 2, impossible using distinct odd K-divisors. Therefore

    gcd(N,E)=1  ⇒  no nontrivial complete common-divisor unitary core.  (2)

This applies at every E, not merely E=2 or to almost-perfect cores. K=1 remains the trivial complete core. Separately, for a normalized core D|K, gcd(K,σ(K))=D|gcd(N,E); if gcd(N,E)=1 then D=1, but (2) rules out its full row without any hypothesis about existence of odd almost-perfect numbers.

Suppose gcd(N,E)=ℓ is an odd prime. A nontrivial complete h-row forces h=D=ℓ. If ℓ is also the smallest prime factor of K, the required sum 2ℓ has only one possible representation in distinct divisors of K:

    2ℓ=1+(2ℓ−1).

Indeed every nonunit divisor is at least ℓ, and two distinct nonunit divisors sum to more than 2ℓ. The number 2ℓ−1 must itself be prime: it is less than ℓ², while every prime factor of K is at least ℓ. Consequently 2ℓ−1 must be a prime divisor of K. This is necessary for just the digit 2ℓ, not sufficient for complete coverage. Since K is square and unitary in N, its exponent in N must be positive and even.

At ℓ=3, the least-prime condition is automatic for any odd K divisible by 3. Therefore

    gcd(N,E)=3 and v₅(N) is 0 or odd
      ⇒ no nontrivial complete common-divisor unitary core.      (3)

For the exact E942 target N=315Q with Q coprime to 3·5·157, gcd(N,942)=3 and v₅(N)=1. Hence (3) applies. The stated target support has this coprimality. This rules out the nontrivial **complete normalized unitary-core strategy** for that family, not the family itself or a gapped-row method.

## Genuine primitive-abundant countercontrols

The actual number 945=3³·5·7 is strictly primitive abundant: σ(945)=1920, E=30, and

    σ(945/3)=624<630,  σ(945/5)=320<378,  σ(945/7)=240<270.

Its only square divisors are 1 and 9, and 2·9−σ(9)=5 does not divide 9. Since any odd K with D|K is square, 1 is its only normalized divisor, even without asking for unitarity or coverage. It is semiperfect because its actual excess is 30=1+3+5+21, with all four distinct proper divisors. Thus primitive abundance and even a small actual E do not force a nontrivial normalized core; weirdness remains an additional indispensable hypothesis.

The same failure occurs at unbounded rank and least prime: the prior `coprime-sparse-countercontrol.md` constructs odd squarefree strictly primitive abundant semiperfect inputs with gcd(N,σ(N))=1 and arbitrarily large least prime. Every divisor is squarefree, whereas every odd normalized divisor is square, so 1 is the only normalized divisor. Their actual excess grows and is not claimed fixed or small. These are existing constructions, not a new proof of them.

## Low actual excess under the complete-core hypothesis

Let N be odd weird and let K>1 be a complete normalized unitary core. With E=De and S=σ(K)/D, the unit core row gives e>S, hence

    E≥D(S+1)=2K>σ(K).                                          (4)

The cited primary low-rank theorems exclude nontrivial odd deficient-perfect cores of ranks 1–3, and identify the unique rank-4 one as K=3003², D=819, σ(K)=18035199. If rank(K)≥5, squareness gives

    σ(K)≥∏_{p∈{3,5,7,11,13}}(p²+p+1)=559091169.

Consequently every nontrivial complete normalized unitary core of an odd weird N has E≥18036018. For E<559091170 the only possible one is K=3003², with 819|E and E≥18036018. These are necessary core conditions; their failure leaves K=1 and other non-complete or non-normalized approaches, and does not exclude the original N. Under gcd(N,E)=1 the stronger all-E obstruction (2) supersedes these numerical thresholds.

## Scope of the signed and gcd tools

For a general deficient unitary K and any common divisor h of K,σ(K), put s=σ(K)/h, d=D/h and e=E/h. The exact same-E identity

    e=sσ(T)−(s+d)T,
    gcd(T,e)=gcd(T,sσ(T))

requires only unitary factorization and h|K,σ(K), with no completeness or rank assumption. The truncated p-adic valuation budget follows as before. If the full h-row is additionally assumed, e>s for a weird input and the proper exterior-row argument gives e≤q s ⇒ gcd(T,e)=1 for q=P⁻(T), arbitrary rank and spread. But (1) then forces d=1: this physical conclusion does not cover new non-normalized cores under full coverage. Partial physical rows can still yield specific representations; their coverage and coefficients must be proved individually. Likewise the one-sided equation is s(σ(T)−T)−dT=e, so the simple d=1 unique-core reconstruction cannot be assumed for arbitrary gapped cores.
