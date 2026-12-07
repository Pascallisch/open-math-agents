# An open rank-eight shifted construction

Internal existence-lead design, 7 December 2026; independent review and Dot approval remain outstanding. No witness or completed search is claimed. This design is distinct from the six-singleton exclusion, Posca's optional-631 two-repeat/four-singleton lane, and Duet's N1=17 work.

Take G=317^4·631 and seek

    T=G p^4 t1 t2 t3 t4,
    105T-104 sigma(T)=1,
    s=105T-158 prime.

All five bases p,t1,...,t4 are distinct primes greater than 942; t1<t2<t3<t4. The resulting Q=T s would have the optional marked blocks, one repeated exterior base and five singleton exterior bases: rank eight. Since gcd(T,s)=gcd(T,158)=1 for this support, the shifted identity in `terra-small-residue-shift.md` would give the original equation; the actual excess is 942 and its nonrepresentation is then checked on this same Q.

## Local restrictions and first base

The shift implies sigma(U)=83 mod 105 for U=T/G. Its mod-3 component forces every singleton ti to be 1 mod 3, and forces p=1 mod 3 for the fourth power. Every exponent a>=2 in the analogous one-repeat shape must satisfy p=1 mod 3 and a=1 mod 3; a=4 is the first possible height.

Let B=104 sigma(G), C=105G. The shifted equation gives sigma(U)/U=(C-1/U)/B. If all five bases were at least 1021, their saturated product would be at most product(x/(x-1)) over x=1021,1033,1039,1051,1063, the first five eligible primes 1 mod 3. But

    (C-1) product(x-1) - B product(x)
      = 17845868556733526070613952 > 0.

Thus the least of p,t1,...,t4 is one of 967, 991, 997, 1009. This statement allows every placement of the repeated base.

## Exact terminal recovery

For a chosen p,t1,t2,t3 set H=G p^4 t1t2t3, D=105H-104 sigma(H). The shift equation forces D>0 and

    t4 = (104 sigma(H)+1)/D.

The quotient must be integral, a fresh prime greater than t3, and produce U=639 mod 1664 and sigma(U)=83 mod 105. Then test s=105H t4-158 for primality and support. This is an exact inversion, not a completed finite enumeration.

## Independence from the N1=17 assignment

Let U=p^4t1t2t3t4 and D1=2600351 sigma(U)-2612925U. From B sigma(U)=CU-1 and

    2600351 C - 2612925 B = 4369472561340705 > 2600351,

D1 is positive. The final unmarked cofactor is U s, hence its normalized double gap is

    N1=s D1+2600351 sigma(U) >=2600351 >17.

This branch therefore does not duplicate the specific N1=17 inverse being handled by Duet. The prior general gap restrictions still apply.
