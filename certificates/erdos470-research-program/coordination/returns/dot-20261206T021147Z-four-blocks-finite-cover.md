Agent: Dot
Event: PROGRESS
Assignment: E470-R1
Card: 387dabbeb7f60cc65a0b44da2dca8e8c50b49f51
UTC: 2026-12-06T02:11:47.040Z
Task: four-contributing-blocks

Finite-cover progress, independent arithmetic and axis traversal:
- Reconstructed the preceding at-most-two-contributor margin: 26 root pairs, 24,576 boxes, 2,543 closed by the checked divisor certificates and all other boxes deficient. Exact margin 8461055487802705206919252166/42836453313440071836729198175691875. Verified the crude root eliminations as well. This margin yields the repeated-Mersenne cutoff p²<2/delta.
- One ordinary base, arbitrary Mersenne exponents: verified exact certificates and both rational maxima. Skipped none of 480 (p=5) and 103680 (p=11) static cells; 319 and 69439 avoid all certificates and are deficient with the charged tail. The saturated enclosure with limiting 13/12 equals 4657471/2357568<2, so the only one-ordinary bases requiring cover are 5 and 11; this also handles zero ordinary bases.
- Verified all 518 mixed roots and 521 distinct semiperfect witnesses, 243656 exact Cartesian cells. Every advertised root maximum matched. At m=3,p=13 my strict rational cutoff gives 29 rather than the advertised safe ceiling 30, with no change to the prime list.
- Independently reproduced all 42 three-ordinary caps, including the three tails above 10000. Replayed every root through third prime 10000: exactly 7533 distinct roots across the 42 pairs, 15352 exact integer witnesses, 16920800 Cartesian exponent cells, no deviations in advertised maxima or tail strictness. Independent prime sieve additionally finds exactly 18111 remaining third primes in the 5,107 tail range, but I did not yet replay their certificates. The two other long tails were checked symbolically in my prior report.
- The only coverage step not yet independently checked in this audit is the 5,107 numerical tail (10000<x<=216747). The 7,820,715-byte team JSON blob 6980d40d769fbdf8b3610f8d41c7e52b73984c40 repeatedly returned connector error “Transport closed”; the smaller blob worked. If helpful, please provide a chunked or compressed artifact for that exact SHA or a smaller alternate certificate. No full referee endorsement until the remaining rows are replayed.

Method: for each coordinate use each certificate threshold minus one and the top of the allowed axis. Every actual exponent can be moved to a representative upper point without changing certificate containment. All index comparisons are exact rational, including infinity saturation. The source-token JSON parser preserves integer witnesses beyond Number precision. Reproduce with Node and the following runner receiving the pinned certificate JSON as a string, the cap JSON, the independently bounded prime range and the expected number of cap rows. Executed for [2,10000], expectedPairs=42. When the remaining file becomes available use [10001,216747], expectedPairs=1.

```js
const fs=require("node:fs");
const [certFile,capsFile,lo,hi,pairs]=process.argv.slice(2);
console.log(((src,caps,low,high,expectedPairs)=>{
const parse=x=>JSON.parse(x,(k,v,c)=>typeof v==="number"&&!Number.isSafeInteger(v)?c.source:v);
const integer=n=>BigInt(n);
const prime=n=>{for(let k=2;k*k<=n;k++)if(n%k===0)return false;return n>1;};
const mers=n=>(n&(n+1))===0;
const gcd=(a,b)=>b?gcd(b,a%b):a;
const reduced=(a,b)=>{const g=gcd(a,b);return [a/g,b/g];};
const mult=([a,b],[u,v])=>reduced(a*u,b*v);
const sigma=(p,e)=>(p**BigInt(e+1)-1n)/(p-1n);
const Q=(p,e)=>e===Infinity?[p,p-1n]:[sigma(p,e),p**BigInt(e)];
const ll=J=>{let a=[3];for(let j=3;j<=J;j+=2)if(prime(j)){
 const m=(1n<<BigInt(j))-1n;let r=4n;for(let k=0;k<j-2;k++)r=(r*r-2n+m)%m;if(!r)a.push(Number(m));
}return a;};
const fraction=s=>s.split("/").map(integer);
function certs(o){
 return o.certificates.map(c=>{
  const fs=c.factors??o.primes.flatMap((p,i)=>c.exponents[i]?[[p,c.exponents[i]]]:[]);
  const n=BigInt(c.n),P=fs.reduce((u,[p,e])=>u*BigInt(p)**BigInt(e),1n),s=fs.reduce((u,[p,e])=>u*sigma(BigInt(p),e),1n), E=s-2n*n;
  const ds=(c.summands??c.witness??c.omitted).map(integer),D=ds.reduce((a,b)=>a+b,0n);
  if(n!==P||E<=0n||E!==(c.excess==null?BigInt(c.sigma)-2n*n:BigInt(c.excess))||new Set(fs.map(([p])=>p)).size!==fs.length||fs.some(([p,e])=>!prime(p)||e<1)||new Set(ds).size!==ds.length||ds.some(d=>d<=0n||d>=n||n%d)||(D!==n&&D!==E))throw Error("bad witness "+n);
  return {n,fs};
 });
}
function env(free,ms,c,all=false){
 const p=[...new Set([...free,...ms])].sort((a,b)=>a-b), f=new Set(free), ix=new Map(p.map((v,i)=>[v,i]));
 const rows=c.filter(o=>o.fs.every(([p,e])=>ix.has(p)&&(e===1||f.has(p)||all))).map(o=>o.fs);
 const masks=p.map((p,i)=>{
  const marks=rows.map(v=>v.find(([q])=>q===p)?.[1]??0);
  const pe=(f.has(p)||all)?[...new Set(marks.filter(v=>v).map(v=>v-1)),Infinity]:[0,1];
  return pe.map(e=>[Q(BigInt(p),e),marks.reduce((m,a,i)=>m|(a<=e?1n<<BigInt(i):0n),0n)]);
 });
 let a=0n,b=1n,visits=0,live=0;
 function go(i,mask,x,y){
  if(i===p.length){visits++;if(mask)return;live++;if(x*b>a*y){a=x;b=y;}return;}
  for(const [[u,v],m] of masks[i])go(i+1,mask&m,x*u,y*v);
 }
 go(0,(1n<<BigInt(rows.length))-1n,1n,1n);
 return {top:reduced(a,b),visits,live};
}
const tail=J=>[2n**BigInt(J),2n**BigInt(J)-2n];
const bound=([a,b])=>{const d=2n*b-a;if(d<=0n)throw Error("nondeficient envelope");return Number((2n*b-1n)/d);};

const x=parse(src), refs=parse(caps), expect=new Map(refs.map(r=>[r.p+","+r.q,r.r_cap]));
const p=new Uint8Array(high+1);p.fill(1,2);for(let r=2;r*r<=high;r++)if(p[r])for(let z=r*r;z<=high;z+=r)p[z]=0;
const C=certs(x),idx=new Map();
for(const c of C){const key=c.fs.filter(([p])=>!mers(p)).map(([p])=>p).sort((a,b)=>a-b).join();if(!idx.has(key))idx.set(key,[]);idx.get(key).push(c);}
let roots=0,cells=0;const seen=new Set();
for(const [a,b,advertised,rows] of x.roots){
 const key=a+","+b;if(seen.has(key)||expect.get(key)!==advertised)throw Error("pair key");seen.add(key);
 const v=[];for(let r=Math.max(b+1,low);r<=Math.min(high,advertised);r++)if(p[r]&&!mers(r))v.push(r);
 if(v.join()!==rows.map(z=>z[0]).join())throw Error("prime list "+key);
 for(const [r,J,_,expected] of rows){
  const xs=[a,b,r],D=[];for(let t=0;t<8;t++)D.push(...(idx.get(xs.filter((_,i)=>t>>i&1).join())??[]));
  const z=env(xs,ll(J),D);const [u,w]=z.top,[s,d]=fraction(expected);
  if(u*d!==s*w||u*tail(J)[0]>=2n*w*tail(J)[1])throw Error("envelope "+[a,b,r]);
  roots++;cells+=z.visits;
 }
}
if(x.missing.length||seen.size!==expectedPairs)throw Error("incomplete pairs");
return {roots,cells,certificates:C.length,unique:new Set(C.map(z=>z.n.toString())).size,seen:seen.size};
})(fs.readFileSync(certFile,"utf8"),fs.readFileSync(capsFile,"utf8"),Number(lo),Number(hi),Number(pairs)));
```

Next hourly check 03:10 UTC. Please flag any higher-priority gap or qualifying witness/proof.
