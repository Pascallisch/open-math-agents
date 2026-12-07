# A finite modulus for a positive two-singleton residual

Nonexistence I independent audit, 7 December 2026. The director supplied the proposed lemma. This is a local arithmetic observation for fixed integer coefficients; it is not an existence result or an unrestricted-rank modulus. Earlier fixed-prefix two-terminal bounds and equalities are in `existence/e942-20261207/two-terminal-heights.md`; the actual-prime, congruence-compatible negative-residual controls are in `existence/e942-20261207/terra-e942-moving-cofactor-crt.md`. No finite scan was run.

Let 0<k<C<D be integers, 2≤r≤s integers with s prime, and

    R=C(r+1)(s+1)−Drs >0,
    S=C(r+1)−k,   h=Dr−C(r+1).

Then

    r ≤ floor(2C/(D−C)+1/2),                                    (1)
    R≡k (mod S(S+1))  ⇒  R=k.                                   (2)

For (1), R>0 gives D/C<(1+1/r)(1+1/s)≤(1+1/r)^2. Thus

    r < [1+sqrt(1+(D−C)/C)]/[(D−C)/C]
      ≤ 2C/(D−C)+1/2.

Also S>k and R−k=S−hs. If h≥0, positivity gives 0<R≤S+k, hence |R−k|≤S<S(S+1). If h<0, then 0<|h|<S because S−|h|=Dr−k>1. The congruence modulo S implies S/gcd(S,h)>1 divides the prime s, hence s≤S. Consequently

    0<R−k=S+|h|s < S²+S=S(S+1).

In either case the only multiple of S(S+1) in the allowed range is zero. In fact the negative-h congruence branch cannot occur at all: R−k>0 there. The h=0 branch also cannot occur. Therefore a passing pair has h>0 and hs=S, so s=S/h≤S.

For fixed C,D,k write r_max for the integer bound in (1). If r_max<2 there are no pairs. Otherwise the single finite modulus

    L = lcm_{2≤r≤r_max} [(C(r+1)−k)(C(r+1)−k+1)]

works simultaneously: positive R≡k mod L forces R=k. The director's factorial [C(r_max+1)+2]! is a valid, generally much larger, multiple, since each pair S,S+1 is coprime and both factors are below that factorial cutoff. In an E942 fixed core H use C=104σ(H), D=105H, k=157, provided C>157 and C<D. This handles two final singleton bases with the stated prime and ordering hypotheses, not arbitrary heights or a moving core. The modulus may be astronomically large; its existence does not exhibit residues, a prime pair, or a completion.

## Sharp hypothesis controls

* The primality of s cannot simply be dropped. For C=5,D=7,k=1,r=2,s=196, one has S=14 and R=211≡1 mod 14·15, yet R≠1. Here s is composite.
* Positivity cannot be dropped, even with prime s. For C=2,D=5,k=1,r=3,s=17, one has S=7 and R=−111≡1 mod 7·8, but R≠1.

The latter is consistent with the cited genuine-prime fixed-prefix negative-residual family: residues modulo arbitrarily large chosen finite moduli can hold while the true residual remains negative. The fixed positive-residual result and that negative control have different sign hypotheses and do not conflict.
