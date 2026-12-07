# Terminal extensions of the sparse E942 control's prefix

Nonexistence I independent bounded audit, 7 December 2026. The director supplied the center certificate and terminal-prime window; the control and its block data are from `actual-excess-directive/angular/order/check-e942-sparse-control.py`. The terminal implication uses the prior `nonexistence/terminal-prime-power.md`, with its stated hypotheses. This concerns one fixed prefix only and is not an E942 or odd-weird nonexistence proof.

Take H=315 times all listed Q blocks except 43202142560108113. Exact arithmetic gives

    H =7342932460058674499064847886545578558309897230761555231105065,
    σ(H)=14685864920117348851400778377823407739133798515858330806648832,
    d=2H−σ(H)=146728917395267749377485995945664779655561298>0.

There are 61439 proper divisors. The first 20 sum to 8018, and an exact bitset certifies all integers [954,7064] as sums of distinct members. Append the remaining proper divisors in ascending order: each coin x satisfies x≤current_sum−2·954+1, with minimum slack 4526. The standard interval-fold therefore proves the genuine proper-divisor center [954,s(H)−954]. The independently written bounded verifier is `check-sparse-control-terminal-terra.py`; it also verifies all other arithmetic below. H≥64·954² and d≥2, as needed by the cited terminal theorem.

For a fresh odd prime q, take its first nondeficient Hq^a. If it is perfect, every later power is semiperfect. If its excess E is positive and at least 954, the cited terminal proper-center theorem makes it semiperfect. If 0<E<954, the recurrence for the preceding deficiency and the saturation condition give

    (σ(H)−954)/d < q < 2H/d.

Indeed, before the first crossing each deficiency is at most d, so E=σ(H)−q d_(a−1)≥σ(H)−qd. The integer interval has exactly one member, 100088415977033525, which is divisible by 25. Thus no fresh odd prime gives a weird terminal extension at any positive height.

For an existing block p^e||H, put C_p=σ(H/p^e). The exact identity E(Hp)=C_p−pd shows that for 13 of the 14 existing prime bases, the true E(Hp) lies in [954,s(H)−954]. The certified proper-H sums represent it, hence Hp and every further multiple Hp^j are semiperfect. The sole exception is p=88494327859513, for which

    E(Hp)=−12984676922282271830393544001090682265103438660717467448386.

This block currently has exponent 1, and in fact its further powers never become abundant: exact arithmetic gives

    d p²−2H = 1149070256710299565163336963179111730118119489242528131710944996094555232 >0.

Equivalently, even the saturated index I(H)·p²/(p²−1) is below 2. Thus every extension on a single base, fresh or existing, either stays deficient or is semiperfect after first abundance. This says nothing by itself about adding two or more new bases.

## Arbitrary height of the exceptional block

The director's extension also checks. Put x=88494327859513, V=H/x, S=σ(V). Independently, V has 30719 proper divisors, the same first 20 and the same initial center; all later divisors fold with minimum slack 4526. Exact arithmetic verifies

    x·954 ≤ s(V)−1908+1,
    (x+1)s(V) ≥ V+1907.

The cited proper-row folding argument therefore carries the proper center [954,s(Vx^b)−954] through every b≥1: use each p^j-scaled proper-V row, then append the distinct proper divisors Vx^j, 0≤j<b. Let

    D=2V(x−1)−Sx=146728917393390800360916262380627916991185776>0,
    d_b=[D x^b+S]/(x−1),
    T_b=2V(x−1)x^b/[D x^b+S].

Then H_b=Vx^b is deficient, d_b increases with b from d_1>1908, and T_b increases to T_∞=2V(x−1)/D. The checked exact floors and fractional intervals are

    floor(T_1)=100088415977033525, divisible by 25;
    floor(T_2)=floor(T_∞)=100088415978312720, even;
    1/2 < frac(T_1),frac(T_2),frac(T_∞) < 3/5.

For b≥2, monotonicity places T_b in the same floor and fractional interval as T_2,T_∞. If a fresh prime q has a first positive crossing 0<E<954, the same recurrence gives T_b−1−954/d_b<q<T_b. Since d_b>1908 and frac(T_b)>1/2, the unique possible integer is floor(T_b), composite in both b=1 and b≥2 cases. Earlier perfect powers and crossings with E≥954 are semiperfect by the preceding argument and the terminal theorem. Thus no fresh one-prime tower above any H_b is weird.

For the multi-prime consequence, if a fresh prime q≤floor(T_1)−1 divides a multiple of H_b, then

    E(H_bq)=d_b(T_b−1−q)>d_b/2>954.

The certified center and terminal theorem make H_bq semiperfect, so every multiple is semiperfect. The integer floor(T_1) itself is composite. Moreover, increasing any of the other 13 existing prime exponents introduces a semiperfect multiple of H. Hence any hypothetical weird multiple of H keeps those 13 heights exactly, has at least two outside prime bases, and every such outside prime is strictly larger than 100088415977033525. This is a necessary structural condition for multiples of this one H; no unrestricted odd-weird claim follows. The bounded verifier checks the rational endpoints and the core-fold prerequisites without traversing b or q.
