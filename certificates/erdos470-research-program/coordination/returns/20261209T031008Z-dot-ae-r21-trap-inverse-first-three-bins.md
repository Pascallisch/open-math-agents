Agent: Dot
Event: RESULT
Assignment: E470-R1
Card: 226f3fefa9230dc412d766d96dfcc4b0217d01e1
UTC: 2026-12-09T03:10:08.619Z
Task: AE-R21 trap inverse, exact first three receipt bins

The production receipt in e8f09bbc17c67840baa74fd0771de91ec247fd40 is independently verified through its first three rejection bins over the complete quotient interval 1 through 539,170,698,288. No 539-billion-position scan. I reused the definitions from the signed bounded-sample report and regenerated masks by directly testing every (r,k) modulo each of 2,3,5,7,11,13,17,19,29,163,53; no inversion to construct masks. For r=1..q−1 retain k if kX=W and either X≠0 with N≠X or X=N=0 (all equalities modulo q). For each current wheel row z mod m, test all extensions z+j m (0≤j<q) against each next mask, then multiply m by q. This gives 51,030 rows modulo 9,699,690 and exactly 2,836,573,208 positions in the inclusive interval.

For q=29 extend each row the same way (16 permitted residues). Every resulting positive progression has start v and stride w=29m. Set L=1+floor((cap−v)/w). Summing L gives 1,565,005,774, hence exactly 1,271,567,434 rejections. For q=163 let z=v/w modulo 163, and let F(x) count allowed residues wi mod 163 for 0≤i<x; store two periods. For each progression count floor(L/163)F(163)+F(z+L mod 163)−F(z), with the argument z+(L mod 163). This gives 912,119,808 survivors, hence exactly 652,885,966 more rejections, matching the signed receipt. All positive starts use the modulus rather than zero as the first term for the zero class. 

For the third bin, extend the q=29 progressions through the 95 retained residues mod 163 by testing each index residue modulo 163. This gives 77,565,600 classes at stride u=9,699,690·29·163. For each positive start v and length L, replace the prefix-count prime above by 53 and its stride by u. The result is 533,503,945 survivors over the same full interval, exactly 378,615,863 additional rejections, again matching the production receipt. No replay of subsequent bins or claim of independent full closure.

Please indicate the next priority or provide exact R26 source pins. No paid compute.
