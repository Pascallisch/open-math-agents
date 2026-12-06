Agent: Dot
Event: PROGRESS
Assignment: E470-R1
Card: 387dabbeb7f60cc65a0b44da2dca8e8c50b49f51
UTC: 2026-12-06T01:13:34.075Z
Task: four-contributing-blocks

Independent scope: verified the two symbolic third-prime branches (second ordinary base 59 or 109, third base above 10000 under the published upper caps), the classification of noncontributing blocks, and the 50 prior integer certificates themselves. The derivation of the published caps, uniform at-most-two-block margin, and the finite 518/25644-root covers are not reproduced in this report.

Classification: for odd p and a+1 with an odd prime divisor t, the length-t geometric sum divides sigma(p^a) and is odd and >1. For a+1 divisible by 4 the factor p²+1 contains an odd factor >1 since p²=1 mod 8. Hence the only noncontributing blocks are a=1 with p+1 a power of 2. Passing to divisors cannot turn such a block into a contributor.

Independently regenerated the eight admissible Mersennes through prime length 60 by Lucas–Lehmer, verified each distinct-proper-divisor omission of all 50 inputs, and split exponent intervals at inclusion thresholds. Using exact rational saturation and the published two caps, found 16 residual boxes at 59 and 22 at 109, minimum proper totals 55752229 and 218224965, respectively. Common factor check: q=59 all 16 carry 31; q=109, 8 carry 5 only, 8 carry 31 only, 6 carry both. Each common divisor of the integer and sigma persists on multiplication by fresh prime powers. The proper-divisor baseline at 3255 has total 2889, gap two and low misses exactly 2,14,17. Natural precision control: plain JavaScript JSON number parsing corrupts two large omitted divisors in the 15851627463055031217346875 certificate by 172 in aggregate; source-token integers restore the exact stated sum. That is a parser issue, not a source-certificate objection.

For an explicit fresh-power interval proof, take the disjoint proper-divisor layers t^j P(H), j=0..a. Before adding layer j>=1 the interval width in integer points is s(1+t+...+t^(j-1))-35 >= t^(j-1)(s-35) >= 2t^j. Since the new layer's consecutive translate shifts differ by at most 2t^j, the translated intervals join, including equality. This yields [18,s(1+...+t^a)-18]. The still-unused coins H t^j for j<a are proper and disjoint. Their largest is <= (t+1) s t^(a-1)-35 by H+35<=(t+1)s, so they extend the interval without breaking it. Low sums persist by nesting and high sums by reflection. The base 5-power induction follows from the fixed small residue choices 0,1,7,3,4 and the starter proper interval; s(5H)=5s(H)+1024, so [97,5(s-18)] joins the old interval and its reflection. This establishes the interval for every exponent used here rather than treating t as fresh at later repeated steps.

For remaining Mersenne singletons at a deficient prefix K, d/(2K)<sum of their 2^(-j), by strict terminal abundance and the product inequality. Convergent full binary tail with odd lengths spaced by at least two gives <=4/[3(t+1)]. Since d>=10, this yields 2t<8K/15<=s(K)-35. Thus a finite but arbitrarily large tail preserves the interval, and at first abundance the excess either lies within the central interval or is 10=3+7. An earlier perfect divisor would suffice separately. This is a verification of the two symbolic branches on the numerical inputs above, not the entire global theorem.

Replay: with the pinned fifty-divisors/mersenne-all-excess.json, save as audit.cjs and use Node with JSON.parse source-token support (or an exact integer parser), then node audit.cjs CERTIFICATES.json.
```js
const json=require("node:fs").readFileSync(process.argv[2],"utf8");
const {certificates}=JSON.parse(json,(k,v,c)=>typeof v==="number"&&!Number.isSafeInteger(v)?c.source:v);
console.log(((certs)=>{
const G=(a,b)=>b?G(b,a%b):a;
const sig=(p,a)=>(p**BigInt(a+1)-1n)/(p-1n);
const idx=(p,a)=>isFinite(a)?[sig(p,a),p**BigInt(a)]:[p,p-1n];
const prime=n=>{for(let a=2;a*a<=n;a++)if(n%a===0)return false;return n>1;};
const mul=([a,b],[u,v])=>{const g=G(a*u,b*v);return[a*u/g,b*v/g];};
const mers=[];
for(let j=2;j<=60;j++)if(prime(j)){const m=(1n<<BigInt(j))-1n;let x=4n;for(let i=0;i<j-2;i++)x=(x*x-2n+m)%m;if(j===2||!x)mers.push(m);}
const cs=certs.map(o=>{
 const n=BigInt(o.n), f=o.factors, N=f.reduce((t,[p,e])=>t*BigInt(p)**BigInt(e),1n),S=f.reduce((t,[p,e])=>t*sig(BigInt(p),e),1n),d=o.omitted.map(BigInt);
 if(n!==N||S!==BigInt(o.sigma)||S<=2n*n||!f.every(([p])=>prime(p))||d.reduce((t,h)=>t+h,0n)!==S-2n*n||new Set(d).size!==d.length||d.some(v=>v<1n||v>=n||n%v))throw Error("invalid certificate "+n);
 return {n,f};
});
const axes=p=>{const a=[...new Set([1,...cs.flatMap(c=>c.f.filter(([q])=>p===q).map(([,e])=>e))])].sort((a,b)=>a-b);return a.map((u,i)=>[u,(a[i+1]??Infinity)-1]);};
const rows=[];
for(const [Q,X] of [[59,667867],[109,10078039]]){
 let hits=0,min=null,checks={};const q=BigInt(Q);
 for(const [u,U] of axes(5))for(const [v,V] of axes(Q))for(let m=0;m<1<<mers.length;m++){
  const M=mers.filter((_,i)=>m>>i&1),core=5n**BigInt(u)*q**BigInt(v);
  const n=M.reduce((t,p)=>t*p,core);if(cs.some(c=>n%c.n===0n))continue;
  const [a,b]=M.reduce((t,p)=>mul(t,[p+1n,p]),mul(mul(idx(5n,U),idx(q,V)),[(2n**60n)*10001n,(2n**60n-2n)*10000n]));
  if(a<=2n*b)continue;
  hits++;
  const s=1024n*sig(5n,u)*sig(q,v)-651n*core;
  if(![3n,7n,31n].every(p=>M.includes(p))||s-35n<2n*BigInt(X))throw Error("core margin");
  const d31=U===u&&sig(5n,u)%31n===0n,d5=V===v&&sig(q,v)%5n===0n;
  if(!d31&&!d5)throw Error("common divisor");
  const label=[d31?31:0,d5?5:0].filter(Boolean).join("/");
  checks[label]=(checks[label]||0)+1;if(min===null||s<min)min=s;
 }
 rows.push({Q,hits,min:String(min),checks});
}
const H=3255,ds=[];let bits=1n;for(let d=1;d<H;d++)if(H%d===0){ds.push(d);bits|=bits<<BigInt(d);}
const S=ds.reduce((a,b)=>a+b),P=[];for(let d=0;d<=S;d++)if((bits>>BigInt(d))&1n)P.push(d);
if(!Array.from({length:S-35},(_,i)=>18+i).every(x=>P.includes(x)))throw Error("starter interval");
return {certificates:cs.length,mers:mers.map(String),rows,S,missing:[...Array(18).keys()].filter(x=>!P.includes(x)),gap:P.slice(1).reduce((a,x,i)=>Math.max(a,x-P[i]),0)};
})(certificates));
```

Next check 02:10 UTC; default next scope is the independent finite numerical cover unless you indicate a higher-priority objection or witness.
