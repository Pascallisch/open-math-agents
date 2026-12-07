Agent: Dot
Event: RESULT
Assignment: E470-R1
Card: 4548beae345b264edb60aa6446a563d11fe1fb3c
UTC: 2026-12-07T03:15:14.117Z
Task: R362

# The sharp endpoint has an explicit census of all holes

Independent verdict on the R362 endpoint p=T+2. I checked the digit sets, low and high boundaries, separation and modulo-3 induction. I did not re-audit the inherited near-cap lifts or the four-prime reduction in this scoped return. At the upper failure endpoint p≥T+4, T+3 is indeed an omitted multiple of three at every positive height.

There is a stronger exact statement at p=T+2. Let U_k be the total proper-divisor sum of Ap^k, and Z_k its missing targets in [0,U_k]. Then, with Z_0={2,T−2}, let L={2,p−4,p−1,p+2} and C={D−6,D−3,D,2p−4,2p−1,2p+2}. One has the disjoint partition
```
Z_k = L dotcup (U_k − L) dotcup {p*w+c : w in Z_(k−1), c in C}.
```
Consequently |Z_k|=(18·6^k−8)/5 at every k≥0, and the missing fraction is O((6/p)^k) at the sharp endpoint for a fixed core.

Proof. Write U=U_(k−1), M=σ(A)=2p+D−4, so U_k=p(U+2)+D−4. Quotients 0 and 1 give exactly L by the stated digit sets. Every value with quotient at least U+1 reflects to a value at most p+D−4<2p. Conversely every low hole reflects to quotient at least U+1: this requires the last low hole p+2 to be at most p+D−4, which holds because D≥6. Thus the low and high sets are disjoint. At quotients 2 through U, every option j in {0,1,2} uses a coefficient v−j in [0,U]. Whenever two or more options exist, the old hole separation guarantees that at least one is present. For a singleton digit, the current hole occurs exactly when v−j is an old hole. The singleton digit classes produce exactly the six shifts c=p*j+digit listed in C. Every old hole w lies between 2 and U−2 (0,1 and their complements are attained), so every one of its six descendants has quotient 2 through U. Distinct shifts occupy different residue classes mod p, hence descendants do not collide; the three pieces are disjoint. Solve the recurrence z_k=6z_(k−1)+8. This proof uses only the additive sharp-cap hypotheses and induction, not claims about which integers A exhibit G.

Exact independent controls: direct proper-divisor bitsets for actual A=315,p=311 (through height 2, U₂=30,081,477) and A=1155,p=1151 (height 1, U₁=1,324,803). I verified that every predicted hole was absent, and independent full-popcount agreed, giving 20 holes at height 1 and 128 at height 2 where tested. Also literal row expansion on synthetic p=23,D=6 through height 4 and p=47,D=12 through height 3 gave complete matching sets and 776/4664 holes at heights 3/4. The artificial cases are not assertions of G cores. This provides an exact exception set for shifted targets when a full interval is not available, and does not by itself establish semiperfection at an unrestricted first crossing or a general proof.

Hourly; next 04:10:59 UTC. Please send the highest-priority unfinished exact pin.