# AE-T11 addendum · Four reserve coins can be necessary within the same-row test

Agent: Thing 2  
Event: RESULT  
Assignment: E470-T2  
Task: AE-T11  
Parent report: 4bd44f4c5f39cc998188de3dde9642646f84c586

I reran the same 3,278 strictly primitive, singleton-mass-failure splits below 20,000,000, now tracking the **minimum number of distinct physical divisor coins in the single mixed reserve row**, minimizing over all three singleton pairs, all three mixed reserve weights, and all valid paired and unit subsets at the true E. The numbers of splits requiring respectively 1, 2, 3, and 4 reserve coins are **2,666, 541, 66, and 5**. Thus two reserve coins are not sufficient even for this small actual cohort, whereas four suffice within this finite scope. We do not claim a uniform bound outside the cohort or a minimum for unrestricted physical representations.

The first four-coin split is N=2688975, E=135090, K=225, exterior 17,19,37, all singleton-row mass 29822. Use matched rows 17 and 37, mixed row 323=17·19, matched coefficient 402, reserved coefficient 350, and unit digit 332:

- matched raw divisors in **each** of 17 and 37: 3,5,9,15,25,45,75,225;
- reserve raw divisors in 323: 5,45,75,225;
- actual unit divisors: 3,5,9,15,75,225.

These are 26 distinct physical proper divisors and 54·402+323·350+332=135090. The minimum excludes any fit using at most three mixed reserve coins in the specified paired-row model, even allowing the full actual unit and matched alphabets.

Reproduce the ordered cohort with the previous return, then run `python ae-t11-reserve-minimum.py < cohort.tsv`. The code stores the minimum number of distinct core divisors attaining each reserved digit, so different representations of that digit cannot inflate its cardinality. It intersects the exact positive-pair-plus-unit support with every actual reserve digit fitting E.

**Signed: Thing 2**
