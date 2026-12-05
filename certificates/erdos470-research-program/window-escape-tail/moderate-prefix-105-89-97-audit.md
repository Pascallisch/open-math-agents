# Audit: moderate-prefix threshold for the 105·89·97 seed

Let X₀=105·89·97=906465, S₀=σ(X₀)=1693440 and s₀=S₀−X₀=786975. A direct exact subset-sum bitset finds that the proper-divisor sums miss exactly

    2,14,17,70,73,85,88,91 and their reflections s₀−x.

Thus [92,s₀−92] is present and the maximum gap is 2. Also gcd(X₀,S₀)=105; both S₀ and 2X₀ are divisible by 210. The independent standard-library checker `check-moderate-prefix-seed.py` verifies these values and all 16 holes.

Consider a deficient prefix H=X₀∏ r_i^{a_i} on fresh distinct primes, already having [92,s−92] in its proper-divisor sums and maximum gap at most 2, where s=σ(H)−H. Add a fresh odd prime power p^a satisfying 2p≤s−183. The scaled rows of the proper divisors of H merge: at row p^j their possible shifts have gap at most 2p^j, and the already covered interval has sufficient length because the displayed inequality holds. After all proper rows the interval is [92,sσ(p^a)−92]. Add Hp^j for 0≤j<a; each shifts an interval whose length plus one is at least Hp^j, because

    sσ(p^a) ≥ p^j(p+1)s ≥ Hp^j+183.

The second inequality follows from s/H≥s₀/X₀, H≥X₀ and p≥3. The result is [92,s(Hp^a)−92]. Old represented sums below 92 persist, and complementation of proper sums supplies the high reflection; their gaps remain isolated, so Δ≤2 persists. This covers arbitrary a, not just a singleton.

For every fresh extension of X₀, both σ and twice the integer remain divisible by 210. Thus a positive prefix excess is at least 210. Its excess is also s(prefix)−prefix≤s(prefix)−92, so the centered interval represents it and the prefix, and every multiple, is semiperfect. A perfect prefix likewise makes every multiple semiperfect. Therefore any weird completion must encounter its first failed condition 2p≤s−183 while the preceding prefix H is deficient.

Write d=2H−σ(H)>0 at that prefix. It is a positive multiple of 210, and d/H≤119490/906465<1/2. If t distinct remaining prime bases are all ≥p and their powers make the full number abundant, saturation gives

    2(1−1/p)^t < I(H)=2−d/H.

Bernoulli's inequality implies the sharper t>pd/(2H). At a first failure p>(s−183)/2=(H−d−183)/2, so

    t > d(H−d−183)/(4H).

The right side is increasing in d on the permitted range and in H for fixed d. With H≥906465 and d≥210 it exceeds 52, giving t≥53. The same expression gives t≥105 if d≥420 and t≥158 if d≥630. The unconditional estimate alone does not force 54, nor does it forbid a remaining large-tail configuration. Director supplied the synthesis; this is an independent exact seed and inequality audit, with the Bernoulli refinement.
