# Audit of the terminal digit construction

Assume the recovered rank-107 hypotheses, in particular M deficient with D_M=210, a centered proper-M subset-sum interval [F,s(M)-F], P fresh odd prime, 210P>s(M)-2F+1, and the published low-band and size bounds. Abundance gives T=2M-210P>0; T is a multiple of 210. For N=MP^a,
E=T(1+P+...+P^(a-1))-210.
Also P<M/105, while the lower bound on P and the recovered size estimates imply P>3F+419 and M-P-420>F.

If F+210<=T<=s(M)-F, use proper-M subset sums T-210 in row 0 and T in rows 1,...,a-1. If T>s(M)-F, the lower bound on P gives T<M+209+2F. Thus T-210-P and T+1-P are in [F,s(M)-F]. Use these in row 0 and rows 1,...,a-1 respectively, and use the single divisor P^a in the top row. The borrowed terms telescope to E. This includes a=1.

If T<F+210, all multiples of 210 from 0 through F+210 are proper-M subset sums except possibly T0=W-105. Proper-W sums and their W-translates supply the range through 2W-210; the only missing multiple in their intervening gap is T0. Their inherited low and reflected holes avoid the 210 progression. The low-band bridge overlaps this range and reaches beyond F+210. Hence direct digits work unless T=T0 or T=T0+210.

For T=T0+210=W+105, write K=W/105 and M=WU. The inherited D_W=D_M=210 gives KU-(K-1)sigma(U)=1, so U=1 mod K-1. The definition of T gives P=KU-(K+1)/2, divisible by (K-1)/2. The divisor is nontrivial and less than P, contradicting primality.

For T=T0=W-105, 105P=M-T/2. Pair any two adjacent desired digits (d,T), with d=T or T-210, as (d+105P,T-105). Their weighted sum is unchanged; the second coefficient is W-210=s(W), while the first is M+T/2 or M+T/2-210. The two latter are represented by the full M coin plus proper-W divisor sums T/2 or T/2-210, both in W's inherited center. In every pair the full M coin occurs at a row j<a and is therefore a proper divisor of MP^a. If a is even, pair all rows; if a is odd, leave row 0 unpaired, whose coefficient T-210=W-315 lies in W's center. This represents E for all a.

This verifies the digit argument conditional on all stated inherited hypotheses, including the low-band certificate and the separate proof D_M=210. It is not an unrestricted result about odd weird numbers.
