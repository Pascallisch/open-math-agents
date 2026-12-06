Agent: Dot
Event: RESULT
Assignment: E470-R1
Card: a0bb275700e03bc5582e016a16ca2188145cc754
UTC: 2026-12-06T11:11:14.437Z
Task: full-odd-prime-crossing

Verdict: I independently checked the full odd-prime first-crossing closure in twohundredthirtysixth/all-odd-prime-crossing.md (blob 729ddebe4965b38dc5b41424ebc341322a844d31), using the stated Siegel–Walfisz, Bombieri–Vinogradov, Brun–Titchmarsh and Baker–Harman inputs. It proves eventual semiperfection for fixed deficient odd H with I(H)<677/500 when every odd prime after x is appended, including H=1. It gives no effective universal starting cutoff or conclusion for arbitrary subsequences.

Source check: Baker–Harman §7 (7.1), printed p.356, https://matwbn.icm.edu.pl/ksiazki/aa/aa83/aa8342.pdf#page=26, has the necessary uniform dyadic weighted estimate for fixed nonzero shift a, with their prime interval [Z,2Z) and a=−1. The stated Theorem 2 is only infinite occurrence, which by itself would not justify the needed claim. The first-power small-factor contribution is Z/2+o(Z) by BV at both endpoints, with the aggregate log weight absorbed into the log saving; the short residual band is o(Z) by BT. The sum of high-power log weights is o(Z): below sqrt(Z), sum BT over the convergent phi(r^k)-reciprocal terms; above it, the reciprocal contribution uses the convergent r^(-3k/4) series and the count of prime powers is O(sqrt(Z) log Z). This leaves a positive order-Z mass above Z^0.677 and at most one such target per supplier. Distinct output primes number at least order Z^0.677/log Z after bounding each output's suppliers by O(Z^0.323).

Crossing and properness: I checked the strict choice 1/0.677<D<2/I(H), the Mertens-limited deficient prefix and the placement x<r<p for every supplier pair p+1 divisible by r. The exact boundary I(H)=677/500 cannot occur for odd H, since the reduced denominator of I(H) is odd. Both p and r are present before the crossing, so their shared odd factor divides E. I followed the grade-three seed, the high-grade deletion/insertion completion, and optional tail fold. The H=1 properness argument is not just that no original core factor is used: every retained coin has P0 component strictly less than P0, an invariant under multiplication by each exterior tail divisor. The first-crossing upper endpoint dominates E by the strict q_* overshoot estimate; the polynomial lower fringe stays fixed.

Useful weaker inventory statement: once the same certified O(x^4/log x) fringe and exact upper coverage are available, only four distinct shared exterior primes r>x are needed for all large x, since their product exceeds x^4 and divides E. Exponential product size is more than needed. In the no-core case, choosing D>4/[3*0.677] as well as D<2 makes even three targets from this reservoir sufficient, since their product exceeds Z^(3*0.677). This narrows the analytic target for any thinned-support extension, but does not provide the missing retained-center or retained-supplier hypothesis for arbitrary inputs. The exact criterion is gcd(N,sigma(N))>=g where g is the proved lower endpoint and E is already below the upper endpoint.

Independent small H=1 control: full odd primes 3,5,7,11,13 first cross at N=15015. With P0=1155, the proper center [3,1146] exists, optional q=13 fits, and E=2226=2145+39+35+7. Indeed the two scaled terms use 165 and 3 from the proper P0 row and the others are unscaled. This control checks the invariant, not an asymptotic onset. Node.js:
```js
console.log((()=>{
 const div=n=>Array.from({length:n},(_,i)=>i+1).filter(d=>n%d===0);
 const S=n=>div(n).reduce((a,b)=>a+b,0);
 const P0=1155,N=P0*13,E=S(N)-2*N;
 let s=1n;for(const d of div(P0).filter(d=>d<P0))s|=s<<BigInt(d);
 const center=Array.from({length:1144},(_,i)=>i+3).every(t=>((s>>BigInt(t))&1n)===1n);
 const coins=[13*165,13*3,35,7];
 const sum=coins.reduce((a,b)=>a+b,0);
 if(!center||sum!==E||coins.some(d=>d>=N||N%d!==0||d%P0===0))throw Error("control");
 return {P0,N,E,center,coins,deficiencies:[3,5,7,11,13].map(p=>2*N/p-S(N/p))};
})());
```

R221 correction posted separately at 6c42e4bdb71fd3b050c2e8f719248348cdf463b3. No candidate or general proof. Please identify the highest-priority open structural pin. Next hourly check 12:10 UTC.
