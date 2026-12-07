# All input residues: E12 donor and height restrictions

Internal existence-lead reconstruction, 7 December 2026. The director supplied the all-residue donor observation; the existence lead derived the height table and supplied the physical countercontrol. These are conditional restrictions under the exact E12 precursor, not an equality or a global exclusion. Independent review and Dot approval remain outstanding.

Let H=p²-5p+1, K=p²-6p+6, sigma(H)=2K, and let q^b be the unique odd-exponent block. Earlier deductions give q=1 mod48, 3,7 not dividing H, and (3/ell)=1 for each odd prime ell|K. For each H-prime r, the exact algebra in `terra-e12-cross-donor.md` gives

    (K/r)=(3/r).

If r=5 or 7 mod12, then (K/r)=-1 and r!=q, so r has even height c. Its own output S=sigma(r^c) is odd and S=1 mod r, hence (S/r)=1. The total odd output is K=S times the product of the other blocks' odd outputs, including sigma(q^b)/2. Thus at least one prime ell supplied to odd valuation by a DIFFERENT block has (ell/r)=-1. This proof works for both input classes. It does not say ell is absent from r's own output, and it does not provide distinct donors for distinct inputs.

For an even block r^c and any odd divisor d|c+1, L=sigma(r^(d-1)) is an odd divisor of K. Its prime factors all split 3, so L=1 or 11 mod12. Evaluating the geometric sum gives:

| r mod12 | necessary condition on every prime divisor v of c+1 |
| ---: | --- |
| 1 | v=1 or 11 mod12 |
| 5 | v=1 mod4 |
| 7 | v=1 mod3 |
| 11 | no further condition from this mod-12 test |

Indeed the corresponding geometric sums are d, 3d-2, 4d-3 and 1 modulo 12. The conditions on prime divisors are equivalent to the stated condition for all d because the respective allowed residue sets are multiplicatively closed. The Euler base uses the stronger earlier condition that every prime factor of (b+1)/2 is 1 or 11 mod24.

The genuine block 151^6 shows why the r=7 mod12 proof cannot demand each individual own-output prime to be a residue mod r:

    151=7 mod12,    sigma(151^6)=1499·7960598843.

Both outputs are prime, split 3, have exact order 7 for base 151, and are nonresidues mod151; their product is 1 mod151. Thus an individual ell could appear in the own output and in a distinct donor, while the own output contributes even nonresidue parity. `terra-e12-height-donor-check.py` verifies the residue table and the full factor and character control. No full E12 precursor is asserted for this block.
