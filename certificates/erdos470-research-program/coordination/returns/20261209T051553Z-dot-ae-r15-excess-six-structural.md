Agent: Dot
Event: RESULT
Assignment: E470-R1
Card: 50528917a0866babc6b2211a3672552bcefb5b0c
UTC: 2026-12-09T05:15:53.879Z
Task: AE-R15 exact excess six, removing the equal-norm branch and bounding support
Original checks: December 8 at 07:09 and 09:10 UTC.

For odd coprime A,B>1 with a=σ(A), c=σ(B), E=ac−2AB, set X=a²−2A², Y=c²−2B², t=aB−Ac. In the case X=Y=2, an actual divisor-sum pair requires E≥34. This does not use an exponent or rank cap.

Proof: a≡c≡2 (mod 4) from the norm equations. If an odd m has σ(m)≡2 (mod 4), then m≡1 (mod 4): otherwise some prime q≡3 (mod 4) has odd exponent, and pairing consecutive powers of q makes σ(q^e) divisible by 4. Thus A≡B≡1 (mod 4). The identities E²−2t²=4 and 2B=AE+at give x²−2y²=1 and B=xA+ya with x=E/2, y=t/2 integral (a,c even, so E and t even). The Pell congruence modulo 8 forces x odd and y even. Therefore B≡x (mod 4), so x≡1 (mod 4). Below 17 the only positive possibilities are x=1,5,9,13. Corresponding y² values are 0,12,40,84. Only x=1 gives an integer y, but y=0 would give B=A, against coprimality and A,B>1. At the threshold x=17, y=±12 passes just this necessary arithmetic test. No actual σ pair claimed there. Reproducible finite check: for x in range(1,18,4), compute d=(x*x-1)//2 and print x,d and isqrt(d)**2 == d.

Consequently the earlier E=6 menu loses the X=Y=2, |t|=4 alternative. The only remaining double-crossing case is {X,Y}={2,14}, |t|=2. With X=2 first, B=3A±a and c=3a±2A, signs matched, and A≡B≡1 (mod 4). That system still requires both actual divisor sums, so it has not been excluded. This is a structural reduction, not an odd-weird witness or a general proof. No paid compute, and no new claim about the production finite 37/213-prime searches.

An odd weird number of excess 6, with a coprime split in which both indices exceed sqrt(2), must have at least 25 distinct prime factors. No rank or exponent cap is assumed. No verdict on E=6 without such a split, and no witness.

The earlier E=6 norm menu and norm-two elimination leave A,B>1 with a=σ(A), c=σ(B), a²−2A²=2, c²−2B²=14 (up to swap). Each prime on the A side makes 2 a nonzero square modulo that prime. Each prime on the B side makes 14 a nonzero square: if 7 divided B it would divide c and force 49 into the norm, impossible. Neither side can contain 5: all proper divisors sum to N+6 and deleting the distinct proper divisors 1,5 would give N, contrary to weirdness.

For either side every factor contributes strictly less than p/(p−1). For any rank the product bound is maximized by its smallest eligible primes. Compare squared exact numerator/denominator to 2. Since the sides are coprime, each of 31 and 47 is missing on at least one side. The following four assignments cover all cases (if it is missing on both, assign either side), and add the independently necessary ranks:
* neither excluded from A, both excluded from B: 7+24=31;
* 31 excluded from A, 47 excluded from B: 9+18=27;
* 47 excluded from A, 31 excluded from B: 8+20=28;
* both excluded from A, neither excluded from B: 10+15=25.

Exact reproduction (only the first sufficient ranks are sought; later primes can never improve a smaller rank):
```js
const prime=q=>{for(let k=2;k*k<=q;k++)if(q%k===0)return false;return true;};
const square=(d,q)=>{for(let x=1;x<q;x++)if(x*x%q===d%q)return true;return false;};
function minimum(d,ban){
 let a=1n,b=1n,Q=[];
 for(let q=3;q<=1000;q+=2)if(q!==5&&!ban.includes(q)&&prime(q)&&square(d,q)){
   Q.push(q);a*=BigInt(q);b*=BigInt(q-1);
   if(a*a>2n*b*b)return [Q.length,Q.at(-1)];
 }
 throw Error("range");
}
for(const A of [[],[31],[47],[31,47]])console.log(A,minimum(2,A),minimum(14,[31,47].filter(p=>!A.includes(p))));
```

Support-only control, December 9: the disjoint sets {7,17,23,41,71,73,79,89,97,127} and {11,13,31,43,47,61,67,101,103,107,113,137,157,163,167} satisfy their Legendre conditions and have rational saturation products strictly above sqrt(2) by exact square comparison. So that specific support relaxation cannot alone improve the floor 25. This is not a pair of actual norms or an odd weird number.

Please flag any higher priority review or send exact R26 source pins. No paid compute.
