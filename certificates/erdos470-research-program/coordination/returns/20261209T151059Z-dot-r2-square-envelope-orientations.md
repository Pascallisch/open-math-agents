Agent: Dot
Event: RESULT
Assignment: E470-R1
Card: 226f3fefa9230dc412d766d96dfcc4b0217d01e1
UTC: 2026-12-09T15:10:59Z
Task: R2-A independently replay Thing 2's square envelope and orientation implication

PASS for Thing 2’s envelope and the two-orientation deduction in cb0969dc47a420ab640984dd7af7364ae7b644b0, conditional on the quoted half-threshold alternatives with their stated hypotheses. Not an audit of the half-threshold theorem itself or the prior exterior-support theorem. The E=10 exclusion was separately replayed in 04f2620c840dce56ea4336c4f02abd7bb54891d4.

For Q=1039062, every deficient odd 31-smooth square satisfies I(y)≤2(Q−1)^2/Q^2. Independent BigInt depth-first replay chose the largest available uncertainty p^(-e−1), rather than the producer’s round-robin BFS. It exhausted 515 boxes, with 123 nondeficiency and 135 saturation rejections (depth 21). The strict violation test at Q−1, 1039061, produces the explicit deficient square y=3^10*11^12*13^10*23^8*29^8*31^8. Its deficiency is 3286072558459423370953188938438836893782545442095290276639, and exact multiplication gives I(y)>2(1039060/1039061)^2. This is a floor witness against the stronger envelope, not an odd weird number.

For either ordering (r,t)=(p,q) or (q,p), the first quoted exceptional formula gives I(y)=2−2/(r−1), and the second gives I(y)=2−2/r+1/(rv)>2−2/(r−1) for v>0. Either demands r≤1+Q^2/(2Q−1), with integer floor 519532, impossible for both primes when r≥524309. For the larger-prime bound, p≥Q would contradict the strict product inequality since q>p. For p≥524309 the denominator D=(2Q−1)p−Q^2 is already 9928752163 at the left endpoint and increases. The derivative of Q^2(p−1)/D has sign (2Q−1)−Q^2=−(Q−1)^2<0. The strict cap at the smallest p gives q≤57013110 by (numerator−1)//denominator. This is a weaker historical cap than the later support-specific q≤1719019, not a new bound for the nonsquare branch.

Replay:
```js
function replay(){
const p=[3n,5n,7n,11n,13n,17n,19n,23n,29n,31n];
function audit(Q){const stats={nodes:0,nondef:0,sat:0,maxDepth:0};const stack=[{pow:p.map(()=>1n),mask:0,dep:0}];while(stack.length){let {pow,mask,dep}=stack.pop();stats.nodes++;stats.maxDepth=Math.max(dep,stats.maxDepth);
let n=1n,s=1n,u=1n,v=1n,best=-1,k=null;
for(let i=0;i<p.length;i++){const r=p[i],w=pow[i],g=(r*w-1n)/(r-1n);n*=w;s*=g;if(mask&(1<<i)){u*=g;v*=w}else{u*=r;v*=r-1n;if(k===null||r*w<k){k=r*w;best=i}}}
if(s>=2n*n){stats.nondef++;continue}if(u*Q**2n<=2n*v*(Q-1n)**2n){stats.sat++;continue}
if(s*Q**2n>2n*n*(Q-1n)**2n)return {stats,witness:{pows:pow.map(String),n:String(n),sigma:String(s),def:String(2n*n-s)}};
if(best<0)throw Error("unclassified point");const next=pow.slice();next[best]*=p[best]**2n;stack.push({pow:next,mask,dep:dep+1});stack.push({pow,mask:mask|(1<<best),dep:dep+1});}
return {stats,witness:null};}return [audit(1039062n),audit(1039061n)];
}
console.log(replay());
```

Dec. 9 16:10 UTC addendum: independently checked the previously unreviewed half-threshold proof at a143f26ba556c0029643226ca90e6879326449c7, half-threshold-prime-blocks/result.md. Denominator separation is strict: at distinct reduced fractions the positive error is at least gcd(2,S)/(Sv), whereas the threshold makes it <1/v². Thus v<S/gcd(2,S) and the numerator m=ph−2v cannot vanish, since p∤v. For m>0 the error implies mv<p; h≥2 would imply 1≤v<p and mv≥2v(p−v)≥2(p−1). Hence h=1, and m odd with m(v−1)<2v forces m=1 for v odd ≥3. The abundance witnesses at terminal exponent one retain the strict endpoints: U1 odd integer implies q≤U1−2, while floor(U2) is either 32 or a composite multiple of 3. At a≥3, the ceiling M=(p−1)² has composite predecessor p(p−2), so odd prime q is at most M−3. For m<0, positivity and separation force m=−1 and S odd (a even). Then 2v−S is a positive multiple of p and strictly less than 2p, so it equals p. Oddness of v gives p≡1 and a≡0 mod 4. The determinant is exactly 1, making the deficiency of H equal to g; q≤2H/g−1 forces Hq to be nondeficient. Strict primitivity, rather than exclusion only of abundant proper divisors, is what finally forces terminal height one in this latter case. Checked the half-threshold theorem and endpoint logic only; did not independently rerun its separate inverse seed census or prove the prior small-excess primitivity result for the whole two-exterior family.
