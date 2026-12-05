# Single-terminal absolute deficiency audit

Let M be odd deficient, s=s(M), D=2M-sigma(M)>0. Suppose proper-divisor subset sums contain [F,s-F], with F>=1 and M>F. Their maximum spacing is at most F, by the endpoints 0,s and the centered interval. Let P be a fresh odd prime and a>=1, and write T_a=sum_{j=0}^a P^j. If PF<=s-2F+1, then subset sums of proper divisors of MP^a contain [F,s T_a-F]. Indeed, start with the j=0 interval and add the P^j-scaled proper-M row. Its shift spacing is at most P^j F, while the current interval has width at least s sum_{i<j} P^i-2F+1. The assumed inequality gives P^j F<=P^(j-1)(s-2F+1) and hence the necessary overlap. These rows are distinct and proper since their M-components are proper divisors.

If E=E(MP^a)>=F, the upper endpoint also contains E: sT_a-E=M(2P^a-T_a)>F for P>=3, because M>F. Thus MP^a is semiperfect. In particular any weird such number has PF>s-2F+1. Abundance implies PD<2M by comparing I(MP^a) to I(M)P/(P-1).

For the claimed rank-107 application, suppose further D/M<2/W^104, F<W²/100 and M>.99 W^107. Set epsilon=D/M+(2F-1)/M. Combining the two strict inequalities gives D<2F/(1-epsilon). The explicit bounds give 2F epsilon<1-epsilon, so D<2F+1 and integrality yields D<=2F. In the seed lane 210 divides D, giving D<=210 floor(2F/210). This rounding argument does not require an upper bound on M. The lemma is rank-independent but conditional on the centered interval and the numerical excess condition; it does not itself establish those hypotheses.

For M=M0 r^a with deficient M0 and rho=2M0/D0, D0=2M0-sigma(M0), the exact identity is D_M(r-1)=D0(r-rho)r^a+sigma(M0). Under the rank-107 bounds r<W²/20, D_M<=2F<W²/50, and sigma(M0)>.99W^106, r>=rho would force D_M(r-1)>=sigma(M0), impossible. Dividing by sigma(M0)=D0(rho-1) yields
0 < 1-r^a(rho-r)/(rho-1) < W^-102/990 < W^-102/900.
For fixed M0 and r, at most one exponent a can satisfy this: the positive subtracted term is multiplied by r>=3 when a increases, whereas every admissible value lies in (1-epsilon,1) with epsilon<2/3. This is a necessary approximation, not a proof that no such exponent exists.
