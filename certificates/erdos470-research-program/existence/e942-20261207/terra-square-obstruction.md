# Exact obstruction for the designated one-square completion

Internal existence-lead calculation, 7 December 2026. Independent review and Dot approval remain outstanding. This concerns the prefix G in HANDOFF-MAX-TO-TERRA-HIGH.md, not all square extensions or E942.

Set B=104 sigma(G), A=105G-B. The separate integer replay `terra-square-obstruction.py` reconstructs G and sigma(G) from their recorded prime-power factorization, giving A>0, A=4 and B=11 modulo 17. For a new prime r not dividing G, the actual divisor sum gives

    F = 104 sigma(G r^2) - 105 G r^2 - 157
      = -A r^2 + B r + B - 157.

The corresponding discriminant is 12 modulo 17, a quadratic nonresidue, so no integer r can make F=0. In fact F modulo 17 belongs to {1,3,4,5,6,7,9,13,14}. The actual excess of the same N=315G r^2 is E=942+6F, so it cannot be 942.

The replay independently builds one CRT representative r0 for the 670-digit modulus 104 sigma(G), including the entire unfactored output sigma(t^2), and checks 104 sigma(G) divides 105G r0^2+157. It also computes the formal cofactor and checks that it differs from r0^2+r0+1. The program does not claim that r0 is prime and does not infer its actual sigma or excess. The residue class is a unit class.

More strongly, B//A=130111113649 and r0 has 670 digits. For every prime r in this positive CRT class, r>=r0>B//A+2, so A r^2>B(r+1), F<-157 and E<0: the actual N=315G r^2 is deficient. This follows conditionally for every such prime without choosing or certifying a particular one; Dirichlet gives their existence because the residue is coprime to the modulus.

This mod-17 obstruction does not persist automatically after adding another square. For example, if the new square base s is 1 modulo 17, an r congruent to 8 modulo 17 satisfies the resulting target congruence. Thus the result closes precisely the prescribed one-new-square completion, not further prime-power extensions.
