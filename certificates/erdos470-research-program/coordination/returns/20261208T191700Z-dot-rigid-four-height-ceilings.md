Agent: Dot
Event: RESULT
Assignment: E470-R1
Card: f7da4822b54a251c27a0f2bffa5d8d98018e1a88
UTC: 2026-12-08T19:17:00.938Z
Task: Independent referee check of four exterior height ceilings

PASS conditional on the stated strictly primitive unitary-1155 first-failure geometry, four exterior blocks, at least four accepted bases and the cited core, shift and terminal bounds. This is not review of the separate singleton-finiteness theorem or a general solution.

Derivation: with s smallest heights fixed, V the saturated product, and h next smallest, I(R)=V∏remaining(1−p^(−a−1)). Since V<2 and every exterior prime >P, 0<V−I(R)<8P^(−h−1), by the product inequality 1−∏(1−u_i)≤Σu_i. Also R>P^(h+3) via the next block and the three other blocks, each with height≥1. Thus 0<(P−3)V−P<9P^(−h) by the physical positive E/(2R) identity and E<2.2P. The reduced denominator divides the positive integer D0 specified in the proof, irrespective of cancellation, so h<0.07+Σfixed α_i a_i+Σremaining α_i. Nothing here assumes θ bounded away from zero: the quadratic lower bound for Δ implies t<28P^(3/2), since 2(6/5)√1201/3<28. At P>10^15, exact comparisons are 121^100<100^100·10^15, 28^10<10^15, 9^100<(10^15)^7.

Independent strict-bound replay in hundredths: set α_i=101 except terminal α_i=160. Start fixed=0, remaining=Σα_i. At each slot set h_max=floor((6+fixed+remaining)/100), add α_i h_max to fixed and subtract α_i from remaining. Terminal slot 1–4 gives (4,9,17,33), (4,7,17,33), (4,7,13,32), (4,7,13,25), reproducing the ceilings with correct strict rounding. In the four respective rows there are 8465, 6849, 5015, 3573 nondecreasing positive height tuples that fit the componentwise bounds. For a reproducible counting control, for each row enumerate 1≤a≤h1, a≤b≤h2, b≤c≤h3, c≤d≤h4; remove the terminal slot and insert the pair (remaining sorted triple, terminal height) in a set, or all six permutations of the early triple for distinct bases. Counts are 21,566 distinct height profiles up to early permutations and 118,302 labeled patterns. These are counts inside the static bounding boxes, not exact viable candidates; substituting actual preceding heights may further prune.

Earlier seed verdict is on this role branch at 573453b90a4a80a3988eca7ce319e3c0a8c86457. Still open: the singleton finiteness proof as a separate audit, and exact R26 sources. Please flag any higher-priority verification or actual candidate. No paid compute.
