# Fourteen squarefree cofactor primes at excess ten

Consider an odd integer n=5ᵃm with a≥2, where m is squarefree and coprime to 15. Write X=5ᵃ. When m has at least three prime factors, 8 divides σ(m). Define the positive integer L=5σ(m)/8−m. The exact excess-ten equation is equivalent to

    m=(5X−1)L−25,      σ(m)=8(XL−5).

Indeed, (5X−1)σ(m)=8Xm+40 gives XL=σ(m)/8+5. Together these identities determine m and σ(m) from X and L.

## Finite support and exponent bounds

At a partial cofactor v with s=σ(v), put d=8v−5s. With r primes still needed, bound the greatest possible limiting abundancy by taking the smallest r compatible subsequent primes. Since 5 divides σ(m) exactly once, one may keep only the earliest subsequent prime with 5|p+1, and no such prime if 5 already divides s. Any future incompatibilities that this optimistic list permits can only decrease the ratio. Advancing the next prime removes coordinates from the ordered pool, so this upper bound decreases. Once 5s times the product of the optimistic successor ratios is at most 8v, the rest of the branch is closed.

Any proper fixed-power prefix has to remain deficient. Indeed σ(5ᵃ)≥31, and adjoining a prime p to a nondeficient prefix u yields excess at least σ(u)>10. Thus a proper prefix satisfies Xd+s>0. For d<0 this bounds X≤floor((s−1)/(−d)). For d>0 with two primes p<q left, the limiting abundance bound gives p≤P=floor((16v−1)/d). Set c=5s. The case dp=c is impossible because 5∤d and p≥7.

When dp<c, deficiency after p gives X<s(p+1)/(c−dp). This bound increases with p. Use the last admissible odd coordinate b≤min(P,floor((c−1)/d)). When dp>c, use the earliest admissible odd coordinate l≥max(previous prime+2,floor(c/d)+1). The implementation may leave a composite coordinate admissible. It rejects divisibility by primes at most 127 only when the coordinate exceeds that divisor. Each discarded coordinate also fails if p|s, gcd(v,p+1)>1 or 25|s(p+1), from gcd(m,σ(m))=1 and v₅(σ(m))=1.

In this latter case set F=(p+1)(q+1) and Δ=c(p+q+1)−dpq. The exact equation makes Δ=5σ(m)−8m a positive multiple of 8. The identity

    (d+c)l(l+1)−(dl−c)F
       = (d+c)(p−l)(q−l) + (l+1)Δ

gives F≤floor(((d+c)l(l+1)−8(l+1))/(dl−c)). Also q<c(l+1)/(dl−c) by the limiting inequality, so the branch closes if its integer upper bound does not exceed l. Otherwise X=(sF+40)/Δ≤floor((sF+40)/8). These bounds cover both sides of the penultimate-prime threshold. Use the greater nonempty bound when trying successive powers of five.

## Fixed-power CRT projection

At fixed X set A=(5X−1)s, B=8Xv, D=B−A>0. For r remaining primes and tail product R, the equation gives BR+40 divisible by 2ʳA. In particular gcd(B,2ʳA)|40. Also gcd(5X−1,v)=1. Before the final prime, persistent deficiency requires a candidate p>A/D. With r primes left, abundance gives p<rB/D. This follows by bounding every factor (1+1/pᵢ) by p/(p−1) and applying (1−1/p)ʳ≥1−r/p.

With two primes left, let l be the smallest odd integer at least both the previous prime plus 2 and floor(A/D)+1. The exact equation is A(p+q+1)−Dpq=40. The displayed product identity above, now with d=D and c=A, yields

    (p+1)(q+1) ≤ floor((Bl−40)(l+1)/(Dl−A)) = H.

Therefore every positive L is in the interval

    ceil((v·l(l+2)+25)/(5X−1)) ≤ L ≤ floor((sH+40)/(8X)).

The cofactor and its divisor sum give two congruences

    (5X−1)L≡25 (mod v),      2XL≡10 (mod s).

The second uses 4s|σ(m) because both unknown prime successors are even. Put g=gcd(2X,s). At an eligible node g|10, and the two reduced moduli v and s/g are coprime. The Chinese remainder theorem gives one progression for L. Each retained L fixes R=((5X−1)L−25)/v and the successor product 8(XL−5)/s. Subtracting R+1 gives p+q, and the quadratic discriminant detects and reconstructs every ordered integer pair. Out-of-bound or nonsquare values fail immediately. The associated controls independently construct 485 integer prefix parameters with prime tail pairs and recover all of them from these bounds and congruences.

An additional exponent-only replay keeps the full X bound at any already-saturated proper prefix. At a free last-pair node it checks only powers larger than the running largest possible X, using the same bounds with an optional small-divisor screen on l. For width 14 it visits 53,600 free prefixes, including 10,272 saturated proper prefixes and 41,307 last-pair windows. Every one of 484,651 tested progressions is empty. The maximum retained bound is X≤98,728,602 at the prefix (7,11,17,19,23,31,47,53,71,103,313,8521), implying a≤11 at this width.

## The exceptional interval

For X=125 and cofactor prefix (7,11,17,19,23,31,47,53,71,73,1061,44207), the projected L interval contains 212,631,419 terms. Put g=gcd(A,D), a=A/g, d=D/g and e=40/g. Then

    (dp−a)(dq−a) = a(a+d)−ed
                 = 72072286406717579754893418115752513190786987583
                 = 15971 · 17471 · 32074449947 · 8053027999116769712432746129.

Both integral factors on the left are positive. A divisor f of the right-hand side yields p=(a+f)/d, q=(a+K/f)/d, so all 16 divisors can be tested exactly. None yields an ordered integral pair. `pole_certificate.py` verifies the factorization and primality with the Python standard library. Larger primes are certified by recursively proving the factors of n−1 and exhibiting a Lucas witness. Terminal factors at most 235,079,407 are checked by complete trial division. The verifier checks the exact value of K before employing the shortcut, so a different long interval stops the run.

## Results and reproduction

The all-power support-first pass at cofactor width 14 reaches 53,600 free prefixes, 10,272 saturated proper prefixes and 41,307 last-pair windows. Of its fixed-power calls, 1,655,102 have two primes remaining, 273 have three remaining and two have four remaining. It checks 675,848 terminal CRT progressions, inspects 214 individual L values and eliminates one exceptional interval by exact factorization. It finds zero ordered integer completions. This independently excludes every exponent a≥2 at this width. Together with the companion support-first computations through width 13, every solution in this family has at least 15 distinct cofactor primes.

The exponent-only proof above and a separate scan fixing each power from 5² through 5¹¹ give a second decomposition of the same conclusion. This latter fixed-power scan starts at the empty squarefree prefix and uses an ordered upper bound from the smallest individually compatible next primes. At each new candidate it checks gcd(8Xvp,2ʳ⁻¹(5X−1)s(p+1))|40 before retaining that candidate. The fixed-power scan checks 189,114 terminal progressions, 214 individual L values and the exceptional factorization. It finds zero ordered integer completions.

```sh
python3 -IB shifted_controls.py
python3 -IB pole_certificate.py
python3 -IB shifted_crt.py 11 12 13 14
python3 -IB shifted_limit.py 14
python3 -IB shifted_crt.py --fixed-through 11 14
```

Use Python 3 with assertions enabled. The five checked outputs are `shifted-controls.txt`, `pole.txt`, `shifted-full.txt`, `shifted-limit.txt` and `shifted-fixed.txt`. The controls need the companion `controls.py` in this directory. The Lean 4.33.1 file `ShiftedArithmetic.lean` proves the successor-product cap, shifted-cofactor recovery and the prefix divisor-sum congruence from the odd terminal factors. Its transcript includes a separate kernel check.

```sh
lean -DwarningAsError=true -o ShiftedArithmetic.olean ShiftedArithmetic.lean
LEAN_PATH=. leanchecker ShiftedArithmetic
```

Codex's formal verification lane derived this shifted-cofactor check for Pascal Wallisch's research team. The parent certificate independently treats the same repeated-five family using a fixed-power product search and separate support bounds.
