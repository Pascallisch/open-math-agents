# Audit: arbitrary number of comparable terminal bases

Let W|M, with proper-W subset sums of maximum gap at most 2 and total s(W)>=D, and let M be deficient with D=2M-sigma(M)>=d0>0. Assume proper-M subset sums have maximum gap <=d0 and contain [F,s(M)-F], with interval length A0>=2pmin. Write S=sigma(M), and assume S>=2pmin for r>=2 fresh primes p_i with maximum/minimum ratio R<=min(s(W)/2,S/D). Then the full-divisor subset sums Y(M)=P(M) union (M+P(M)) have maximum gap <=D.

For unused full M-divisor rows of weights u<=v<=Ru and a current interval of length at least 2u, fold u times the proper-W sums, then v times those sums; the second fold works because u*s(W)>=2v. Finish the remaining u-row coins in sorted order using the v-row width >=uD, then finish the remaining v-row coins using the u-row width uS>=vD. The greedy fact is that, if full subset sums have maximum gap D and divisors d_i are sorted, d_i-sum_{j<i}d_j<=D. This remains usable after reserving any already added coins; they contribute their lengths to the current interval.

For each total degree 1<=j<sum a_i, the bounded-composition slice 0<=e_i<=a_i, sum e_i=j is connected by moving one unit between coordinates. Every move changes the monomial weight by at most factor R, so adjacent weights in the sorted slice have ratio <=R. Each such slice has at least two weights. Group the first two and greedily add the others. At degree 1 the original center has length >=2pmin. At every later degree, the minimum row must use pmin (otherwise moving one unit from a larger prime to pmin lowers its weight); its completed pmin-parent has weight u/pmin and gives outside width Su/pmin>=2u. After the first group add the unused root M coin; the width already includes full rows and exceeds M. This constructs the interval [F,S(sum of all lower monomials)-F] without reusing any divisor.

If E>=2F-1, the top proper-M row, scaled by the top monomial w, folds because its shifts have gap at most d0*w and S*lower=E+D*w. If F<=E<2F-1, the accumulated lower-row interval already contains E (after two full rows its upper end exceeds 2F-2). Smaller E needs a separate low-sum certificate. Thus this is a rank-independent comparative-base criterion conditional on the seed, center, gap, and low-excess hypotheses, not a general theorem that odd weird numbers do not exist.

## Maximal-deficiency-band corollary

Suppose additionally d0=2h>=10, W>max(100d0,d0²/2), A0>=3d0(F+D), r>=2 remaining fresh prime bases with r<=d0/4, and pmin>A0/d0. Assume the normalized D/d0 is a positive odd integer, as in the unitary odd-h seed setting. With epsilon=2/(3d0), M/A0<=1+epsilon. Saturation gives D/d0<2r(1+epsilon)<2r+1, so the odd normalized deficiency is <=2r-1. In the extremal band D/d0=2r-1, saturation also yields
pmin/pmax > (2r-1)/(2(1+epsilon))-(r-1) >= 5/16,
because (r-1)epsilon<=1/6; hence R<4. Moreover pmin<2rM/((2r-1)d0)<=4M/(3d0). These bounds and d0>=10 give A0>=2pmin and S>=2pmax. Also s(W)>D because r<=d0/4 and W>d0²/2. Finally I(M)>=I(W) implies D/M<=d0/W and S/D>=2W/d0-1>199, so S/D>R. The rank-free grouping theorem therefore covers the maximal normalized-deficiency band for every terminal exponent pattern, conditional on its inherited low-excess certificate; no conclusion about the lower bands is implied.

The weaker S>=2pmin condition also suffices in the maximal-band corollary. Independently, if M=WU is unitary and proper-W sums have gap <=2, any odd prime u|U with u<W fills the old gap (s(W),W): for u<=s(W), the interval [s(W)+1-u,W-1-u] intersected with [0,s(W)] has min(u,2h-1)>=3 integers, so it contains a proper-W sum; if s(W)<u<W, u itself fills it. Thus the exact gap test needs no lower roughness assumption on u.

## General proper-W spacing delta

The grouping theorem does not require 3|W. If the proper-W subset-sum maximum gap is delta>=1, replace initial width 2u by delta*u and replace the ratio condition s(W)/2 by s(W)/delta. The first u-row fold needs delta*u; after it, u*s(W)>=delta*v folds the v row. The residual u and v full-row conditions remain s(W)>=D and S/D>=R. Thus A0,S>=delta*pmin suffice to start each degree, since the minimum monomial contains pmin.

In the maximal normalized-deficiency band, delta<=d0/2 gives delta*pmin<2M/3<A0,S from pmin<4M/(3d0), and s(W)/delta>198>R. The weaker sufficient delta<=3d0/[4(1+epsilon)] also gives delta*pmin<A0 using A0>=M/(1+epsilon). This is a generalization of the comparable-block and maximal-band arguments only; the separate lopsided argument using the 3Q divisor still requires 3|M.

## Replacing the seed's mod-4 condition by suffix roughness

Let W=hK be odd with h odd and D(W)=2h, so sigma(W)=2h(K-1). For an odd unitary completion WV, suppose its excess is the exceptional value W-h=h(K-1). Writing B=(K-1)/2 gives B(2 sigma(V)-1)=KV. Since gcd(B,K)=1, B divides V. Thus when B>1, any missing prime factor of B in the suffix support excludes this low hole; in particular it is excluded if every suffix prime exceeds B. This replaces the use of K=1 mod4 for low-excess coverage. The normalized deficiency KU-(K-1)sigma(U) remains odd for odd K,U.

The valuation v2(E)=1 itself still holds for odd unitary completions because K is odd, hence sigma(W)=2h(K-1) is divisible by 4. What is lost without K=1 mod4 is the automatic valuation exclusion of W-h, and the optional inverse-candidate mod-4 sieve using K=L=1 mod4.

In the k=1 two-terminal case, the saturated numerator L(P+Q-1)-PQ remains a positive even integer. The all-ratio (3,2) truncation loses less than 3/2, so it stays positive; the singleton-axis numerators remain positive even as well. The former comparable-ratio (2,2) truncation relied on a multiple of 4, but is unnecessary when using the arbitrary-exponent grouping theorem. The lopsided inverse arguments require their other hypotheses, including a 3Q divisor where used, the strong fringe, and exclusion of the exceptional low hole; the optional mod-4 sieve is not transferred.
