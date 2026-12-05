# Positive excess does not imply the E=14 equality

Take

    N=3·5²·7⁴·89²·97⁴·71²·2399²·286243.

All displayed bases are prime and 11,13 do not divide N. Direct divisor-sum multiplication gives

    N=1048654541663727162112484303412225,
    E(N)=1333729302106508525786058638>0,
    gcd(N,σ(N))=7.

The complete prime factorization of σ(N) is

    2⁴·7·11·31²·433·2801·5113·8011·10223·13297·262321.

Each odd factor other than 7 satisfies (−21·286243/ℓ)=+1. Exactly one 7 occurs, from σ(286243)=286244=4·7·10223. Thus the example meets the listed local input/output and positivity checks, but its true excess is not 14.

Two exact-equality restrictions already separate it. Since 5|N, E=14 would require σ(N)≡4 mod5, but the control has σ(N)≡3 mod5. Since 49|N, E=14 would require σ(N)≡14 mod49, but the control has σ(N)≡21 mod49. These are actual exact-equation filters, not consequences of the output-character condition alone. The input exclusion 11,13∤N does not forbid 11 from appearing in σ(N), as it does here.

The dependency-free `check-e14-positive-control.py` verifies primality by trial division, all divisor-sum factors, the gcd, the two residues, and each Euler character. The example is an abundant local control, not an odd-weird witness.

The control is also semiperfect by the previously certified raised-core gap-two chain. For Y=3·5²7⁴89²97⁴, s(Y)=122614997657765929, so the initial half-gap threshold floor((s(Y)−183)/2)=61307498828882873 exceeds all three fresh bases. The refreshed threshold only increases; the resulting full proper center of radius 92 contains the displayed E. This semiperfection conclusion depends on that earlier certified center/chain theorem; the factorization and residue checks above are independent of it.
