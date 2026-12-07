# Fixed Euler bases via norm-five unit reduction

Internal existence-lead calculation, 7 December 2026. The director noticed the q=41 argument applies to all odd Euler heights and requested the unit/sign audit. It is related to the earlier project's `quartic48-seed-phase.md` norm-five unit work, though this reduction uses a different quadratic field and precursor. Independent review and Dot approval remain outstanding. There is no global Euler-prime bound or witness.

Assume the exact E8 precursor, with p>7 prime, t=p-2 odd, M=t²+t-1, and unique odd-exponent Euler block q^b. Write M=q^b y²=q z², where z=q^((b-1)/2)y. Then x=2t+1 and z>0 satisfy

    x²-4q z²=5,       x=3 mod4,       p=(x+3)/2.

Thus any exclusion for this norm equation applies to every odd b, not just b=1.

## A finite per-q criterion

Let D=4q and take ANY positive integers u,v with u²-Dv²=1 and v>0; a fundamental unit is unnecessary. Starting with x,z>0, define the inverse transform

    x'=u x-Dv z,      z'=u z-v x.

Because x>sqrt(D)z and u>v sqrt(D), x'>0. If z'>0, then 0<z'<z, since u-v sqrt(D)=1/(u+v sqrt(D))<1. Repeating therefore reaches a positive pair with z'<=0. Such a pair satisfies u z<=v x and hence z²<=5v². All positive boundary seeds can be checked exactly. This descent starts with z>0, which is without loss because the equation contains z²; stopping before a negative z' includes both signs of the second embedding. Squaring the unit if needed makes u=1 mod4, so x mod4 is preserved. Similarly, if an odd prime ell divides v and u=1 mod ell, x mod ell is preserved.

## Four fixed Euler-prime exclusions

The stdlib replay checks the displayed norm-one units and every boundary z; it obtains exactly these seeds:

| q | (u,v) | floor(sqrt(5)v) | positive reduced (x,z) |
| ---: | --- | ---: | --- |
| 29 | (9801,910) | 2034 | (11,1), (2251,209) |
| 41 | (2049,160) | 357 | (13,1), (397,31) |
| 101 | (201,10) | 22 | none |
| 269 | (13449,410) | 916 | none |

For q=29 the unit preserves x mod7 and both seeds give x=4 mod7. Thus p=(x+3)/2 is divisible by 7, impossible for prime p>7. For q=41 the unit preserves x mod4 and both seeds give x=1 mod4, contradicting odd t and x=3 mod4. The remaining two q admit no positive norm-five solution at all. Therefore q=29,41,101,269 are excluded as Euler bases at every odd height.

## The limit of norm-only lane arguments

The exact paired-residue controls p=47,M=q=2069 and p=23,M=q=461 satisfy the norm equation with z=1, have prime p and q, and lie in the paired (p,q) mod60 lanes (47,29) and (23,41), respectively. But their actual sigma(M) values are 2070 and 462, versus required 4050 and 882. Thus norm, parity, primality and those residue lanes alone do not exclude either full lane; the actual divisor-sum equality or further conditions remain essential. The director supplied the corrected p=47 control.

Replay `terra-e8-euler-pell.py` for the four finite seed certificates and `terra-e8-pell-lane-controls.py` for the two exact paired-lane controls. Neither script scans the p range or asserts that the stated controls satisfy the precursor equation.
