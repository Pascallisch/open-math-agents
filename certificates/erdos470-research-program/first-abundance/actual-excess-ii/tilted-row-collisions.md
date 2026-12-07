# Local row occupancy and true-excess collision limits

7 December 2026. The director supplied the strictly primitive E=6 control N=32445 and its unique local witness; 8925 was a previously recorded primitive control. This note responds to the director's excess-sensitive global subset-count surplus. It does not assert that E=2 is represented or challenge any established E=2 result.

## A sufficient row-overlap test

Let C and D be disjoint sets of actual proper divisors of the same N, with F(x)=∏_(c in C)(1+x^c) and G(x)=∏_(d in D)(1+x^d). For integer E≥0 and a finite integer interval I=[l,u], define

    U_F(I) = {t in I : [x^t]F(x)>0},
    U_G(E−I) = {s in [E−u,E−l] : [x^s]G(x)>0}.

If |U_F(I)|+|U_G(E−I)|>u−l+1, then the two supports intersect after reflection t↦E−t. The corresponding subsets are disjoint physical divisors and sum to the actual E. This requires no completeness of either row, and the criterion also applies to more general disjoint packets than valuation rows. It is a sufficient local test, not a consequence of the global subset-count bound.

A positive tilt can give certified lower bounds for the distinct support counts. Suppose F has m coins, z>1, and coefficients c_t. Its number C_F(I)=∑_(t in I)c_t of subsets with sums in I satisfies

    C_F(I) ≥ 2^m − z^(−u−1)F(z) − z^l F(1/z).                (1)

The two subtracted terms bound respectively all sums above u and all sums below l. If every coefficient in I is at most B_F, then |U_F(I)|≥max(0,ceil(L_F/B_F)), where L_F is the right side of (1). One universal B_F is binomial(m,floor(m/2)): subsets with the same positive sum form an inclusion antichain, so Sperner's theorem applies. Tighter row-specific coefficient bounds can be substituted. Apply the same calculation to G on E−I; if the two lower bounds exceed |I|, the E witness follows. Directly computed finite row supports or sharper window bounds may succeed where the simple two-tail estimate is too weak.

## True-E control: no local collisions

The director's N=32445=3²·5·7·103 is strictly primitive abundant, with E=6 and τ(N)=24. Every divisor appearing in a sum of positive divisors equal to E is at most E, and the eligible divisors are exactly 1,3,5. Their truncated generating function is

    (1+x)(1+x³)(1+x⁵) mod x⁷ = 1+x+x³+x⁴+x⁵+x⁶.

Each coefficient through the *actual E* is at most one, and [x⁶]=1: the unique witness is 6=1+5. There is therefore no equal-sum collision at any sum ≤E, although the global number 2^23 of proper-divisor subsets is much larger than the 32452 integer positions from zero through the proper-divisor total 32451. Global multiplicity cannot force an E-local collision, nor can a localization theorem require two different witnesses at E. This is not a weird example: E is represented.

For a literal row application, use the coprime split A=9, B=5·7·103. Among coins ≤6, row a=1 contains 1,5 and row a=3 contains 3. The two rows' supports are {0,1,5,6} and {0,3}. On I=[5,6], the first has two attained values and the reflection of the second has one, namely 6. Thus 2+1>|I|=2 proves the unique hit. The unused full-block rows and all larger coins cannot contribute to E, but are not needed for this witness.

The separate strictly primitive input 8925=3·5²·7·17 has the same E=6, the same eligible divisors and the same unique coefficient pattern. The companion `tilted-row-collisions.py` checks both exact inputs, each maximal deletion, the local generating coefficients and the 32445 row intersection. Neither count multiplicity nor the generic tilt bound alone supplies the two required distinct-support estimates in arbitrary inputs. For E=2, an odd integer has no distinct positive-divisor subset summing to 2, consistent with the existing E=2 results.
