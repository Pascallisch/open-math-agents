# Close triples at the deficit-six ten-factor prefix

Let m=3·5·7·11·547·1291=815634435 and consider n=mxyzw with distinct primes m−11<x<y<z<w. If z−x≤10 and n is primitive abundant, n is semiperfect. This completes the complementary case to the wide-gap calculation at this prefix. The two arguments impose no upper size cutoff on n. [Wide-gap calculation and core profile](ten-outer-wide.md)

Run the scalar and prime-range verifiers with Python 3.9 or newer and assertions enabled.

    python3 -B -I check_ten_outer_wide.py
    python3 -B -I check_ten_outer_close.py

## A central interval from three copies of the core

Write S=σ(m)=2m−6, T=S−m=m−6 and P for the ordered proper divisors of m. Their subset sums cover [3,T−3] and their ordering gap is 2. The previous verifier gives m−4≤x≤⌊4m/3⌋, m+26≤y≤⌊3m/2⌋ and w<m². In the close case h=z−x is at most 10. It is at least 6, since three distinct odd primes above 3 in a span of four would include a multiple of 3.

Take the three disjoint divisor lists P, xP, zP. They attain every sum of the form

    d + xa + zb = d + xv + hb,     v=a+b,     3≤a,b,d≤T−3.

Set c=⌈m/12⌉. For any integer v∈[c,2T−c], b runs through [max(3,v−T+3), min(T−3,v−3)]. The difference of the endpoints is at least c−6. At fixed v the intervals contributed by consecutive b overlap or touch, since their starting points differ by h≤10 and each interval has T−5 integer positions. The resulting interval has length at least T−5+h(c−6). From v to v+1 the starting point increases by at most x+h=z. The scalar verifier establishes T−5+6(c−6)≥⌊4m/3⌋+10, so the intervals for consecutive v overlap or touch as well.

The first endpoint at v=c is L=3+xc+3h. Complementing each of d,a,b about T gives the last endpoint V₀−L, where V₀=T(1+x+z). Hence the three lists together attain all of [L,V₀−L]. This argument only needs the margin L<3m². The finite calculation below handles all excesses up to that uniform bound.

## Adjoining the other layers

Write Lₘₐₓ=3+⌊4m/3⌋c+30. An entire layer kP can extend a central interval with margin L and current total V whenever 2k≤V−2L+1, since the original ordering gap of P is 2. Append yP first. Its condition follows from 2y≤T(1+2(m−4))−2Lₘₐₓ+1. The total is now V₁=T(1+x+y+z).

Next append xyP, xzP, yzP and xyzP. For the first pair, 2xy≤T(1+x+2y)−2Lₘₐₓ+1≤V₁−2L+1. To check the first inequality uniformly, maximize 2xy−T(x+2y) at x=⌊4m/3⌋, y=⌊3m/2⌋. It increases in each variable since x≥m−4>T and 2y>T. The xy layer contributes Txy≥2yz, enough for both remaining pairs.

Abundance gives 1/x+1/y+1/z>9/(4m) as shown in the wide-gap proof. Since 9T≥8m, the total from the three pair layers alone exceeds 2xyz. The previous total V₁≥2L, so the xyz layer also extends the interval.

The resulting list consists of P times every divisor of xyz. Its total is V=T(1+x)(1+y)(1+z), and its ordering gap is at most 2z. For the initial layers P,xP,zP, the gap contributed by a scaled copy kP is at most 2k, even before considering the previous layers. Each later entry satisfies the interval extension condition and hence has negative gap. For the last prime w the verifier checks 2zw≤V−2L+1 using w<m². Thus appending the w-scaled list gives the entire interval [L,(1+w)V−L] using distinct proper divisors of n. Deficiency at mxyz gives E=σ(n)−2n<σ(mxyz)=S(1+x)(1+y)(1+z), which lies below the upper endpoint because (1+w)T≥S+1 and (1+x)(1+y)(1+z)≥L.

## Checking small positive excesses

The verifier sieves every prime x in [815634425,1087512580] and tests every prime pair x<y<z≤x+10. For the fixed core v=mxyz, put Dᵥ=2v−σ(v)>0. The excess at a fresh final prime w is E=σ(v)−Dᵥw. Its minimum positive value over **integers** w>z occurs at w=⌊(σ(v)−1)/Dᵥ⌋ if this exceeds z. Testing integers also covers every admissible prime.

The sieve produces 616,331 triples. All 616,331 are deficient at v and have a positive excess for some integer w>z. The smallest possible positive excess across the whole range is 71,601,025,265,638,249,392. It occurs at (x,y,z,w)=(815634871,815634877,815634881,500195406570408), where the deliberately unrestricted integer w is composite. This excess exceeds 3m²=1,995,778,594,673,307,675. Therefore every positive excess lies inside the verified subset-sum interval. Its complementary subset of proper divisors sums to n.

## Optional replay with complete divisor lists

    python3 -B -I check_ten_outer_divisors.py

For each u=mxyz, this replay computes the exact subset sums of all 64 divisors of m and appends the other 447 proper divisors of u in increasing order. Exact unions of intervals and their translates through entry 5x establish a central interval [L,Tᵤ−L] at that stage, with Tᵤ denoting the current total. Each later divisor d satisfies d≤Tᵤ−2L+1 and extends this interval. The ordering gap is 6 throughout. The final integer bound for w satisfies 6⌊(σ(u)−1)/Dᵤ⌋≤Tᵤ−2L+1, so adjoining the w-scaled list preserves the interval.

Across the 616,331 triples the largest margin proved by this method was 2,990,659,490. The minimum deficit at u was 1,769,592,271,057,036,901,922. The least positive excess was 71,601,025,265,638,249,392, in agreement with the coefficient calculation above.

Codex prepared this calculation for Pascal Wallisch, building on the team's divisor-subset certificates and ten-factor reductions. A separate C++ segmented prime sieve with 128-bit integer arithmetic reproduced both the triple count and the minimum excess. [Earlier work and contributor credits](ten-squarefree.md)
