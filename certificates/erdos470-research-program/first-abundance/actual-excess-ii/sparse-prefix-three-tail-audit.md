# Sparse H: gap ten and minimal three-tail transfer

7 December 2026. The director proposed this extension. The sparse H, exceptional x, the proper center and the old-height/prime restrictions are from Nonexistence I's `sparse-control-terminal-audit-terra.md`; the two-tail transfer is checked in `sparse-prefix-two-tail-audit.md`. This note checks the new gap and minimality steps; it does not redo the earlier 61439-divisor center audit.

The H-divisors below 954 are

    1,3,5,7,9,15,21,35,45,63,105,315,317,951.

Their total is 1892 and the largest value of coin minus sum of earlier coins is 10, at 951−941. Inductively adjoining each coin shows their subset-sum set on [0,1892] has maximum gap at most 10. For any P divisible by H with proper-divisor center [954,s(P)−954], these H-divisors are proper P-divisors. Their sums overlap the center because 1892>954; complementing them within the full set of proper P-divisors produces an overlapping high fringe. Thus the *full* proper-P subset-sum set has maximum gap at most 10.

The earlier row-fold proof therefore works whenever q·10≤s(P)−1907, while the separate condition (q+1)s(P)≥P+1907 is unchanged. For all intermediate multiples of H it suffices to take q≤

    B₁₀=floor((s(H)−1907)/10)
       =734293246005867435233593049127782918082390128509677557554186.

The exact check gives 6U²=60106146078286591173301260422543046<B₁₀, U=100088415978312721. Applying the same gap argument after every fold maintains the sharpened bound because the next intermediate integer remains a multiple of H and has the proper center.

Now suppose a divisibility-minimal odd weird multiple N of H has exactly three distinct exterior bases r<s<t, at arbitrary positive heights. The earlier audit forces its original heights to be fixed except x's, and r,s,t>T_b where H_b=(H/x)x^b and T_b=2H_b/d_b<U. Saturating all three factors and using Bernoulli gives

    (1−1/r)^3 < 1−1/T_b,      so r<3T_b.

After saturating r, put A=(r−T_b)/(T_b(r−1))>0. Saturating s,t and using Bernoulli gives (1−1/s)^2<1−A, hence

    s<2T_b(r−1)/(r−T_b)<6U²<B₁₀.

The last estimate uses frac(T_b)<3/5, so integer r>T_b has r−T_b>2/5, and T_b>2. Consequently the sharpened fold applies to the entire r- and s-blocks, leaving a proper center for P=H_b r^a s^c.

Every proper divisor of N that is still divisible by H is deficient: if perfect or semiperfect it would make N semiperfect, and if weird it would contradict the chosen divisibility minimality. Thus P is deficient and all earlier t-powers P t^i, i<e, are deficient. The fixed 5- and 7-blocks make σ(P) divisible by 4; as P is odd, d(P)=2P−σ(P)≡2 mod4, so d(P)≥2. Also P≥64·954². The existing unrestricted terminal-prime-power theorem `nonexistence/terminal-prime-power.md` therefore applies to the first nondeficient P t^e=N: actual E≥954 would imply semiperfection. The low-coin and parity check from the two-tail audit leaves E=630 or 942.

For an arbitrary odd weird multiple of H with exactly three exterior bases, select a divisibility-minimal weird divisor still divisible by H. The prior audit excludes zero or one exterior base. If the selected divisor has two, the earlier two-tail theorem gives its actual excess 630 or 942; if three, the argument above gives the same. This is a conclusion about a *divisor's own actual excess*, not necessarily the original multiple's excess. Neither value is constructed.

`sparse-prefix-three-tail-audit.py` checks the 14 low coins, their exact maximum subset gap, B₁₀ and the bound 6U²<B₁₀. The quantitative endpoint and old-height facts remain explicitly attributed to the preceding independent audit.
