# Excess two after adjoining two arbitrary prime powers

No odd integer of the form $n=mp^a q^b$ satisfies $\sigma(n)=2n+2$ when $m\leq 40{,}000{,}000$, $p<q$ are distinct odd primes coprime to $m$, and $a,b\geq 1$. The same exclusion holds with one fresh prime power. The core $m$ may have repeated prime factors. Both appended primes and both exponents have no imposed size limit. Thus an odd excess-two witness must retain a cofactor larger than 40 million after removing any two whole prime-power blocks. This result concerns the excess-two construction for Erdős 470(i).

## Bounds

Write $S=\sigma(m)$, $D=2m-S$, and $E=2$. For an odd solution, $\gcd(n,\sigma(n))=1$, so every prefix formed of complete prime-power blocks has $\gcd(m,S)=1$. A nondeficient prefix $u>1$ cannot have a nontrivial coprime complement $v$, since $\sigma(uv)\geq 2u(v+1)>2uv+2$. The empty core $m=1$ cannot become abundant with two odd primes, since $(3/2)(5/4)<2$.

For a deficient prefix $M$, put $T=\sigma(M)$ and $\delta=2M-T$. Its final block $q^b$ obeys

$$
(2M-\delta q)q^b = T+E(q-1).
$$

When $b=1$, $q=(T-E)/\delta$. When $b\geq 2$, the excess of $Mq$ must be strictly negative. Each multiplication by $q$ replaces the excess by $q$ times its preceding value plus $T$, and $T>E$. The displayed identity gives $q<2M/\delta$. Hence

$$
T/\delta<q<2M/\delta=T/\delta+1.
$$

There is at most one integer in this open interval. A division and an exact prime-power test find its only possible exponent.

For two blocks, the prefix $mp$ must be deficient. Otherwise every remaining multiplication would lead to excess greater than two, since the unchanged cofactor is at least $m>1$. Thus $p>S/D$. The limiting prime-power Euler factors give $S(p/(p-1))^2>2m$, hence $p<4m/D$. Set $X=p^a$ and $Y=q^b$. When $Dp<2m$, deficiency of the complete first block gives $X<S/(2m-Dp)$. Equality $Dp=2m$ is impossible since $p$ is odd and coprime to $m$.

For $Dp>2m$, the positive integer

$$
A=Spq-2m(p-1)(q-1)=2m(p-1)-(Dp-2m)q
$$

gives $q\leq Q$, where $Q=\lfloor(2m(p-1)-1)/(Dp-2m)\rfloor$. Expanding the two geometric sums gives

$$
(AY-Sp)X=SqY+K,\qquad K=E(p-1)(q-1)-S.
$$

The right side is positive, hence $AY-Sp\geq1$. If $Y\leq 2Sp$, then $X\leq 2S^2pQ+EpQ$. If $Y>2Sp$, then $AY-Sp>Y/2$ and $X<2SQ+2EpQ$. In both cases $X\leq 2pQ(S^2+E)$. The verifier enumerates the finite list of first powers and applies the final-block criterion to each deficient prefix.

The second implementation uses the identity

$$
(AX-Sq)(AY-Sp)=(p-1)(q-1)(2mS+EA).
$$

The two factors on the left are positive integers. Bounding the first by their product and using $A\leq SpQ$ yields $X\leq SQ+(p-1)(Q-1)(2mS+ESpQ)$. For each prefix this replay scans $\lceil(T-E)/\delta\rceil\leq q<2M/\delta$ and iterates the excess recurrence. On that interval $E_{j+1}-E_j=q^j(2M-\delta q)>0$.

## Reproduce

Use C++17 and Python 3.9 or newer. Run from this directory with assertions enabled.

```sh
g++ -O3 -std=c++17 core_sieve.cpp -o /tmp/erdos470-two-powers-cores
/tmp/erdos470-two-powers-cores 40000000 > /tmp/erdos470-two-powers-cores.txt
python3 -IB prime_powers.py --control
python3 -IB prime_powers.py < /tmp/erdos470-two-powers-cores.txt
g++ -O3 -std=c++17 replay_cores.cpp -o /tmp/erdos470-two-powers-replay
/tmp/erdos470-two-powers-replay 40000000 > /tmp/erdos470-two-powers-replay.txt
cmp /tmp/erdos470-two-powers-cores.txt /tmp/erdos470-two-powers-replay.txt
python3 -IB power_replay.py < /tmp/erdos470-two-powers-replay.txt
```

The multiplicative segmented sieve and independent additive divisor-sum sieve yield the identical 725,289 eligible odd cores. They use the two smallest eligible odd primes to upper-bound the Euler factors. Any prime dividing the core or its divisor sum is ineligible. The main search covered 808,257 first primes, 20,601,783 first powers and 5,478,431 repeated-final-base divisions. No integral final system survived, even before testing primality of the final base. The independent replay checked 12,823,701 coprime first powers and 3,266,609 integer final-base orbits. Small reference cases recover all six patterns of simple versus repeated exponents with one or two appended bases. Codex prepared these verifiers for Pascal Wallisch, building on the team's earlier search for excess two with distinct appended primes.
