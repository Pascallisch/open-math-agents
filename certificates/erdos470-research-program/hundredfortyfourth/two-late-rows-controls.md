# Actual deficient two-prime repair controls

For each odd deficient core C below, let Y be the subset sums of all divisors of C, and let [F,U] be the indicated actual full interval of Y, with W=U−F+1. The primes q,r are fresh and exceed W. The exact bitset replay verifies the indicated interval and

    n>2U−F+1,  n<=3W+2,
    n not in Y,  n−q not in Y,  n−r not in Y,  n−q−r in Y.

Thus n is genuinely missing with zero or one of these new prime coins, yet the two-prime row represents it. The table also verifies gcd(C,sigma(C))|n and, for the odd target, C is square. These last conditions are necessary excess screens, not assertions that n is actually an excess.

| C | sigma(C) | [F,U] | W | n | q,r | old-divisor representation of n−q−r |
|---:|---:|:---|---:|---:|:---|:---|
| 315 | 624 | [3,306] | 304 | 630 | 313,317 | 0 (empty sum) |
| 495 | 936 | [23,418] | 396 | 954 | 457,461 | 1+9+11+15=36 |
| 525 | 992 | [18,449] | 432 | 994 | 467,479 | 5+7+15+21=48 |
| 2025 | 3751 | [23,1703] | 1681 | 3753 | 1721,1733 | 1+3+15+25+45+75+135=299 |

For example, the last row gives 3753=1721+1733+299, a direct proper-divisor-sum certificate in Cq^a r^b for any positive a,b, even though neither prime coin repairs it alone. It uses an odd target and a square core, so the indicated parity screen passes.

All four controls have I(C)q/(q−1)r/(r−1)<2 by exact cross multiplication, so Cq^a r^b is deficient at every finite exponent: the displayed target cannot be its actual positive excess without further factors. Moreover, the odd target 3753 is impossible at all ranks for any extension of 2025, by the exact output character: sigma(2025)=11²·31 and (−7506/11)=(−7506/31)=−1. These are subset-sum controls, not weird-number witnesses or asserted exact E values.

Replay: python3 two-late-rows-controls.py (SymPy). It checks every divisor, interval entry, primality, freshness, missing target, explicit represented remainder, screens, and strict saturation inequality using exact integers.
