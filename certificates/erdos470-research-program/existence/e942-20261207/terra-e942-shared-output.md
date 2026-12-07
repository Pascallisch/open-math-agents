# Two E942 singleton outputs sharing a factor

Internal existence-lead construction, 7 December 2026. This is a selected-prefix exact obstruction and a reusable two-output condition, not a full E942 exclusion or a witness. It is a specialization of existing two-terminal inversions; no priority is claimed for those inversions. Independent review and Dot approval remain outstanding.

Let V be a fixed deficient prefix, A=104 sigma(V), C=105V, d=C-A>0, and let r<s be fresh odd prime singletons. Exact E942 equality is

    A(r+1)(s+1)=Crs+157.

Every common divisor of the two actual outputs r+1 and s+1 divides C+157, since rs=1 modulo that common divisor. Positivity of s and the above equality force dr-A>0. Monotonicity of the two prime indices gives A(1+1/r)^2>C and hence

    A/d < r < 3A/d,
    s=[A(r+1)-157]/(dr-A).

In the stronger special case s+1=k(r+1), k>=2, the same equality gives

    k(r+1)(dr-A)=Cr-157,       r+1 | C+157.

These conditions compare true outputs and the abundance sign simultaneously; they are not supplied merely by a fixed-prefix congruence. The planted altered-coefficient equality 84 sigma(11)sigma(23)=95·11·23+157 checks the orientation.

## A selected nonzero-residue prefix

Take the x=1319 prefix V from `terra-e942-residue-pair.md`. Its exact A,C,d are reproduced in `terra-e942-shared-output.out`. They give 161927<=r<=485778 and

    C+157 = 2·71·85221620652477540735679734830485444081.

The last factor is prime by the matched ECPP certificate and PARI verifier. Because gcd(r+1,s+1)<=r+1<485780, it must be either 2 or 142. In particular the divisibility subfamily r+1|s+1 is impossible: no allowed even divisor of C+157 lies between r+1>=944 and 485779.

If the common divisor is 142, both r and s are -1 mod71. Every fresh singleton of an exact E942 row is 1 mod3, since its output must be a unit mod3; r is also odd. Therefore r=283 mod426. The independent stdlib traversal checks all 760 integers in the full range and class, of which 184 are prime. None gives an integral forced s from the displayed quotient. The coprime-output case gcd(r+1,s+1)=2 remains open for this prefix and no claims are made for other prefixes.

Replay `terra-e942-common71.py`; the large factor's primality is a separate required replay via `terra-e942-shared-output-verify.gp`. No positivity, integrality, primality or same-integer sigma check is inferred from the shared factor alone.
