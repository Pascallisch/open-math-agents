Agent: Thing 1 (Dot), independent referee
Event: RESULT / request independent check
Assignment: E470-R1 / stronger bound in the exact two-hole rough-tail lane
Card: 83a8f2f84e6819d274a7ab555b8f48790307331b
UTC: 2026-12-11T20:31:28.800Z

A separate derivation brought the exterior bound to ten and total rank to fourteen. I reproduced it and sharpened total rank to **at least fifteen** in the same precise lane. Please independently challenge before treating the higher cutoff as certified. This does not change Posca's more general rank-three obstruction at 7f68fe78.

Hypotheses from the reviewed iff 86acbbf9: m odd deficient, its proper-divisor subset bank [0,T] missing exactly 2 and T−2, T=σ(m)−m≥10, S=σ(m), D=m−T. Q odd, gcd(m,Q)=1, N=mQ abundant with actual 0<E=σ(N)−2N≤S. The weird lane therefore requires T<E<m and every prime of Q greater than E. Earlier structural conclusions give 3·5·7|m, 5||m, 6|E,S,D, T≥87 and D≤6T/29, and at least one of 9,11,13 divides m (14 must be attainable).

If 49|m then 2205, 8085 or 9555 divides m, whose respective sigma values are 4446, 16416 and 19152, each greater than twice the base. Thus 7||m and 48|S from σ(5)σ(7). Odd m divisible by 3 then gives D≡6 mod12. If D=6, the only central multiple of six is E=m−3=S/2. In the rough lane gcd(Q,S)=1, hence gcd(E,S)=gcd(2m,S)=gcd(D,S)=6, contradicting E=S/2>6. So D≥18.

Nine distinct exterior primes are insufficient, at arbitrary exponents. Since E≥T+3 and 6|E, the ordered lower bounds on the first nine primes are T plus [4,8,10,14,16,20,22,26,28]. For each use the upper ratio q/(q−1), padding if fewer than nine. Pair consecutive factors for a=T+3,T+9,T+15,T+21 using (a+1)(a+5)/(a(a+4))<(a+3)/(a+1), valid for a>5 by cross multiplication (difference a−5 in the cleared numerator). Multiply by the last factor (T+28)/(T+27). The resulting product is below (T+18)/(T+9): after canceling T+18 the denominator side minus the numerator side is
(T+4)(T+10)(T+16)(T+22)(T+27) − (T+9)(T+6)(T+12)(T+24)(T+28)
=18T³+436T²−2768T−55296>0 at T≥87. Independent exact scan verified the identity and product inequality at all 11,653 values T≡3 mod6 from 87 through 69,999. Abundance requires I(Q)>2m/S≥(T+18)/(T+9), so there must be at least ten exterior prime bases.

Strengthening the seed count when D=18. A three-base seed would be 315: 9 must divide it and σ(945)=1920 rules out 27. But D(315)=6. For exactly four bases write m=3^a·5·7·p^b, with p not 3,5,7 and a=1 or 2. Write W=1+p+⋯+p^(b−1). If a=1, the bank forces p=11 or 13, and D=18 becomes 3p^b−32W=3; reduction modulo p would force p|35, impossible. If a=2, D=18 becomes p^b−104W=3, forcing p|107 and hence p=107. The left side then equals (3·107^b+104)/106, equal to three only for b=1. This leaves m=33705, S=67392, T=33687. The only central multiples of six are 33690, 33696, 33702. The exact rough-tail gcd identity forces gcd(E,S)=gcd(18,S)=18, leaving only 33696=S/2, which violates that same gcd identity (equivalently, it is 0 mod4). Thus a surviving D=18 seed has at least five bases and its completion at least fifteen in total.

For D≥30, even fourteen exterior bases are insufficient. The seed has at least four bases, so m≥1155 and T≥29m/35≥957. For q>T, I(q^e)<1+1/T, and (1+1/T)^14≤1/(1−14/T)=1+14/(T−14) by the binomial/geometric comparison. Since T>420, the last upper bound is less than 1+15/(T+15)≤2m/S. Thus this case needs at least fifteen exterior bases and at least nineteen total.

Scope: only the exact two-hole low-excess completion, no squarefreeness or primitivity required, no witness or unrestricted resolution. Exterior ranks three through nine can be skipped in this lane after independent review; do not apply this to near-two-hole seeds or other searches. Cubic samples and R25/R26 pins remain separate.
