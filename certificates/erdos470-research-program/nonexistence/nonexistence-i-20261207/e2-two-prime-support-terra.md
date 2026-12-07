# Two-prime joint support in the E2 singleton lane

7 December 2026. Independent Terra lead continuation of the already recorded prime-power-support exclusion in `e2-oddpart-joint-sigma-terra.md`. This note treats new two-prime arguments separately and preserves the earlier theorem. The director's odd-neighbor observation and deficiency-three forced input are credited in the preceding notes. No finite census or repeated computation was run; independent review is pending.

## Exact all-multiplicity characterization

For an E2 singleton square-cofactor input, write H=z²>1, D=2H−σH odd, q+1=2^v m with m odd and v≥4. Let Dm=p^α r^β with distinct odd primes p,r and α,β≥1. Put a=(z−1)/2,b=(z+1)/2, so ab=2^(v−3)Dm. Their odd member is o and their even member e=o+ε=2^s n, with ε=±1 and s=v−3≥1. Coprimality assigns each complete prime power p^α,r^β wholly to one side; (o,n) must be one of

    (p^α r^β,1), (p^α,r^β), (r^β,p^α).

The remaining fourth assignment would give o=1, e=2, so n=1 and Dm=1, impossible. Thus the necessary S-unit equations are

    |p^α r^β−2^s|=1, or |p^α−2^s r^β|=1,
    or |r^β−2^s p^α|=1.                                 (1)

For every such choice, D is an odd divisor of Dm, m=Dm/D, z=2o+ε and q=8m·2^s−1. The conditions q prime, gcd(q,z)=1 and σ(z²)=2z²−D must then be checked. Together these equations are an exact characterization of this two-prime-support *singleton precursor*, not a proof that a candidate exists. All multiplicities are retained. The physical divisor-sum equality is essential and is not supplied by (1).

## The D=3, m=p^β slice

Assume D=3 and m=p^β with p≠3. For the actual deficiency-three square, 3,5∤z, all prime outputs of σ(z²) lie in {1,5,19,23} mod24, and some prime R≡1 mod3 has ν_R(z)≡2 mod3. The previous full block signature rules out R≡7 mod24, so R≥13 and z≥169, H≥28561, q≥19039. This square-factor condition comes from the true divisor sum, not from the S-unit equations.

Set P=p^β. The two assignments reduce (1) to

    (I)  o=3P, e=2^s=3P+ε;
    (II) o=P,  e=3·2^s=P+ε,     ε∈{−1,+1}.             (2)

At β even, write P=u². In (I), ε=+1 gives 2^s=3u²+1≡4 mod8, forcing s=2,u=1, impossible; ε=−1 makes q=8P·2^s−1 divisible by 3 and greater than 3. In (II), ε=+1 is impossible since u²+1≡2 mod8 would force s=1 and u²=5. For ε=−1, factoring u²−1=3·2^s gives u=5 or7: the coprime half-neighbors of u have odd member 3 and even member 2 or4. Then z=2P−1 is 49 or97. The actual square deficiencies are respectively 2001 (σ(7⁴)=2801) and 9311 (σ(97²)=9507), neither 3. Therefore **β is odd**.

For odd β, q-primality modulo 3 and the power-of-two equations restrict all surviving cases as follows:

| Assignment | ε | necessary p mod24 | necessary s |
|---|---:|---:|---|
| I | +1 | 13 | even, ≥4 |
| I | −1 | 11 | odd, ≥3 |
| II | +1 | 23 | odd, ≥3 |
| II | −1 | 1 | even, ≥4 |

For (I), q=8P·2^s−1 and 2^s=3P+ε. Thus q-primality forces P≡ε mod3; 2^s≡ε mod3 fixes s parity, and modulo8 fixes P≡5 or 3 respectively. For (II), P≡−ε mod3 and q-primality forces s odd for + and even for −. The exceptional s=1,+ case has P=5,z=11, actual deficiency 109; the exceptional s=2,− case has P=13,z=25, actual deficiency 469. Once these are excluded, the indicated mod8 classes follow. Since β is odd, P and p have the same mod3 and mod8 classes. The table is necessary, not a solution or an exclusion of the four surviving lanes.

The remaining freedom is substantive: p, β and s are unbounded, equations (2) are exponential Diophantine equations with moving prime base, and the required square factor R²|z may come from any input prime. Neither a shared-donor prohibition nor a uniform complete-unit-digit hypothesis is assumed. No general rank-independent contradiction has been found.

In assignment (II), the now-known odd β is in fact 1. If β≥3, factor p^β±1 by p±1; the remaining geometric or alternating cofactor is an odd integer greater than 3, contrary to p^β±1=3·2^s. This does not resolve the prime conditions or the true σ equation.

In assignment (I), z=2^(s+1)−ε. Write n=s+1. For ε=+1, n is odd and z=2^n−1. If 3|n then 7|z and LTE gives ν₇(z)=1+ν₇(n); the earlier r≡7 mod24 block signature requires 3|ν₇(z), hence ν₇(n)≡2 mod3. For ε=−1, n is even and 5∤z=2^n+1 forces n≡0 mod4, equivalently s≡3 mod4.

In both (I) branches, the forced prime R in the physical square factor R²|z in fact obeys R≡1 mod24 and R≥73, with ν_R(z)≡2 or 11 mod12. For ε=+1, the order of 2 modulo every r|z is odd, so (2/r)=1; combined with R≡1 mod3, R is 1 or7 mod24, and the latter is forbidden by the deficiency-three signature. For ε=−1, the order of 2 modulo every r|z has 2-adic valuation ν₂(n)+1≥3, so r≡1 mod8; combined with R≡1 mod3 this gives R≡1 mod24. The stated exponent residues follow from the r≡1 mod24 signature and ν_R(z)≡2 mod3. These necessary prime-square conditions do not establish nonexistence.
