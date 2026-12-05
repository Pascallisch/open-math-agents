# First recursive-replay failure and a bare-coin fallback

Let Y,C and the lower-row interval be as in `../hundredthirtyeighth/next-many-prime-obstruction.md`. Write c=2F-1, M0=max(D,Dp-S), A_C=D-delta-c/C>0 and W_C=S(sigma(C)-C)-c. Failure to recover the proper top row gives D(YC)/C>A_C, while failure to admit the next fresh prime q gives q>W_C/M0.

If n distinct fresh primes remain and their completion is abundant, order them q_i>=q+i-1. Saturation and the telescoping product give
q*D(YC)/C < 2Yn-(n-1)D(YC)/C,
so n>A_C(q-1)/(2Y-A_C)>A_C(W_C/M0-1)/(2Y-A_C). Also sum_i 1/q_i>A_C/(2Y). If C>=2c and delta<=D-1, then A_C>=1/2 and W_C>=SC/p-c. Thus the count lower bound grows on the scale C/p² for fixed root data. These are necessary bounds; they do not bound arbitrary rank.

A conditional bare-coin bootstrap is possible. Suppose q1<=W_C, and q_i<=W_C+sum_{h<i}q_h for i<j. The distinct bare prime divisors q1,...,q_(j-1) can be added to the outside interval. If the resulting width is at least M0 q_j, apply the existing replay property to the entire fresh q_j copy of the C lower rows; no coin in that copy was used. Its q_j C/p row then supplies enough width to insert the previously withheld full C row, as in the final-prime ladder. Earlier bare prime coins remain independent optional divisors. This is only a conditional row bootstrap; its top endpoint and the actual excess still require separate verification.

Abundance or reciprocal mass alone cannot force that bootstrap's starting condition. For any such deficient YC and any H>W_C, choose sufficiently many distinct fresh primes >H. Divergence of the prime reciprocal sum makes their singleton index product eventually exceed 2/I(YC), so their completion is abundant and has the required reciprocal mass, yet no bare prime fits the original interval. This is an arithmetic control to the proposed implication, not an odd-weird witness and not a proof that the completion cannot be semiperfect. A successful argument needs additional structure or a different source of width.

## Paired bare-prime offsets

Suppose a disjoint set of fresh prime coins is partitioned into bins of diameter at most W_C. In each bin pair sorted primes from the outside inward. For each pair (q_i,r_i), requiring exactly one coin adds the two shifts q_i,r_i; since r_i-q_i<=W_C, the current interval remains connected. After all pairs it is
[F+sum q_i, L_C-F+sum r_i],
with width W_C+sum(r_i-q_i), where L_C=S(sigma(C)-C). The two coins in every pair are reserved and distinct from the old rows. This interval is centered at radius F+sum q_i relative to the total L_C+sum(q_i+r_i).

A bin containing n_i distinct odd primes has sum of outer-pair differences at least 2 floor(n_i²/4). Summing over b bins gives at least (n²/b-b)/2, by Cauchy. This is a valid quantitative way to enlarge width even if no bare prime fits the original W_C. It does not ensure that the actual excess reaches the shifted lower endpoint, or that an untouched base lies within the resulting replay threshold.

Actual additive-row control: Y=45, C=7*11*13=1001, F=8, S=78, D=12, smallest base 7, gives W_C=26739 and M0=12. Take the first 400 primes in [30000,50000], from 30011 through 34123. They all exceed W_C but occupy a bin of diameter 4112. Their 200 outer-pair differences sum to 407664, giving width 434403, exceeding M0*34127=409524 for the next untouched prime 34127. The forced sum of the 200 lower choices is 6208436, so target location is a real additional issue. This is an actual arithmetic row-width control; YC=45045 is already abundant, so it is not a deficient first-failure example and is not a weird witness.

## Paired-start recursive replay: endpoint bookkeeping

For Z=YC with H=D(Z)>=D, the full-Z gap is at most max(D,DC-L)=H, where L=S(sigma(C)-C)=DC-H. The proper-Z sumset also has gap <=H: its top proper-Y row has gap at most D C, and the lower-row span is L. With an initial outside width (M0+1)v, the replay of lower C rows still works when the bare coin v is reserved: its first full-Y row without divisor 1 has gap <=(D+1)v and contributes (S-1)v; subsequent full rows and recursive fresh-prime copies have the earlier margins, with L_previous-c paying for the one lost initial unit.

For two rows u<=v, the conditions L-1>=H+1 and v/u<=min((L-1)/(M0+1),(sigma(Z)-1)/(H+1)) suffice. Replay the lower C rows in each copy, then complete the withheld top-C rows: the two lower contributions bridge the first full-Y top, and the completed opposite Z row plus the remaining lower contribution bridge the second. The same adjacent-ratio and degree-parent argument processes all lower Z rows at arbitrary finite rank when its stated initial width and parent condition hold.

There is a necessary bookkeeping step in the final excess comparison. If all completed rows retain their bare scale coin omitted, the available lower-coin total is smaller than the full lower-grid total E+H*top by the sum of those omissions; E>=2(F+A)-1 alone does not pay for that loss. Restore every omitted bare scale immediately after completing its row unless it is one of the originally reserved paired-prime coins. It is unused and fits because the completed row has already added (sigma(Z)-1) times its scale. The paired bare coins are already included exactly once in the initial paired interval's total and must not be re-added. After this restoration, the lower pool has the full lower-grid total and the stated actual-excess top-row inequality follows. This fixes the endpoint accounting; the theorem remains conditional on the paired-start width, adjacent-ratio, target-radius and recovered-prefix hypotheses.
