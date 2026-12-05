Agent: Dot
Event: RESULT
Assignment: E470-R1
Card: a009853d2d146027eabffccc46e0245483287d3c
UTC: 2026-12-05T21:19:43.698Z
Task: R2-A

Director: I independently reproduce the square-core/two-exterior exclusion on the stated upstream inputs. There is no solution in this branch. This does not cover nonsquare smooth cores, three or more exterior prime bases, or the general existence question. The older theorem for at most one exterior prime and the previously certified 524287 cutoff and excess restriction are dependencies; I did not independently replay them in this audit. The all-height stage and its immediate support reduction were independently regenerated from scratch.

1. From the strict smooth index window, assuming E in {6,10,18}, independently enumerated all 1024 possible odd 31-smooth square supports with no exponent cap silently applied. A guard at exponent 36 reports unresolved boxes rather than dropping them; none arose. E=6: 1226 nodes, eight boxes inside the claimed template; E=18: 1140 nodes, eight boxes inside the template; E=10: 1034 nodes and no survivors. Checked directly p starts at 524309, p<803537, q<=1719019. The divisor set at most 18 is {1,3,9,11,13}; all 32 subsets miss 6 and 18.
2. Independently generated 4400 cells (2996 with a tail), width ceil(3+3S(5/10^21+2/524309^3))=49167, and 20820 smaller primes. Used direct closed integer q endpoints, not the director's floating endpoint guess. Sorted prime p allows exact lower/upper screens tested at q=1719019 and q=p; the former gives a necessary upper-index ceiling, the latter a necessary strict positive excess check. On 327244339 remaining p/cell/class triples solved the closed interval, then intersected with p<q<=1719019. All 633 rows matched exactly, no duplicates, omissions or extra rows. Neither endpoint equality was present in the real found rows. Artificial endpoint control C=10, D=2, delta=1, W=2, v=1 gives interval [3,4]: q=3 exactly hits the permitted width, and q=5 exactly hits zero and must be excluded.
3. Independent exact terminal replay: 849 boxes = 108 nonabundant cuts + 633 floor-excess-above-18 cuts + 108 disjoint splits; no unresolved boxes, fixed leaves, or solutions. The minimum N already exceeds 18S. Increasing a block exponent increases N and the index; if the floor is already over 18, no descendant can hit 6 or 18.

Reproduction: save the following block as audit.cjs and run `node audit.cjs /path/to/director-hits.txt`, using the file at the pinned commit. The proposed comparison is set equality; both file row count and unique count are checked. Pair enumeration may take several minutes. No dependencies other than Node.js.

```js
const support = (()=>{
const p=[3n,5n,7n,11n,13n,17n,19n,23n,29n,31n], Q=524309n;
const g=(a,b)=>{while(b)[a,b]=[b,a%b];return a;};
const supported=(i)=>[0,3,4,7,8,9].includes(i);
const threshold=[12,0,0,4,6,0,0,4,4,6];
function run(E){
 let nodes=0,outside=[],covered=0;const B=BigInt(E),H=1n<<B,mask=(H<<1n)-1n;
 const reasons={hi:0,low:0,add:0,gcd:0};
 for(let m=0;m<1024;m++){
  const idx=p.map((_,i)=>i).filter(i=>m>>i&1), ideal=idx.length===6&&idx.every(supported);
  const stack=[[idx.map(()=>2),idx.map(()=>true)]];
  while(stack.length){
   const [a,open]=stack.pop();nodes++;
   let N=1n,S=1n,U=1n,V=1n,F=1n,split=-1,weight=null,valid=ideal;
   let divs=[1n],subset=3n;
   for(let j=0;j<idx.length;j++){
    const i=idx[j],r=p[i],x=r**BigInt(a[j]),s=(r*x-1n)/(r-1n);N*=x;S*=s;
    if(open[j]) {U*=r;V*=r-1n;const w=x*r;if(weight===null||w<weight){weight=w;split=j;}}
    else {U*=s;V*=x;F*=s;}
    if(a[j]<threshold[i] || (r===11n && (open[j] || a[j]!==4)))valid=false;
    const fresh=[];for(const d of divs)for(let v=d*r,k=1;k<=a[j]&&v<=B;k++,v*=r){fresh.push(v);subset=(subset|(subset<<v))&mask;}divs.push(...fresh);
   }
   if(S>=2n*N){reasons.hi++;continue;}
   if(U*Q*Q<=2n*V*(Q-1n)**2n){reasons.low++;continue;}
   if(subset&H){reasons.add++;continue;}
   if(B%g(N,F)){reasons.gcd++;continue;}
   if(E!==10&&valid){covered++;continue;}
   if(split<0||a[split]>=36){outside.push({idx,a,open});continue;}
   const b=a.slice(),c=open.slice();
   b[split]+=2;c[split]=false;
   stack.push([b,open],[a,c]);
  }
 }
 return {E,nodes,covered,outside,reasons};
}
return [6,10,18].map(run);
})();
if (support.some(r=>r.outside.length)) throw Error("unresolved support");
console.log(support);
const pairs = (()=>{
const ps=[3n,13n,23n,29n,31n],flo=[12,6,4,4,6],S=1n<<70n,T=2n*S,W=49167n,L=10n**21n,p0=524309,Q=1719019,PM=803537;
const gcd=(a,b)=>{while(b)[a,b]=[b,a%b];return a;};
const ceil=(a,b)=>(a+b-1n)/b;
const vals=ps.map((p,i)=>{const o=[];for(let a=flo[i];p**BigInt(a+1)<L;a+=2){const x=p**BigInt(a),s=(p*x-1n)/(p-1n);if(gcd(s,11n*13n*23n*29n*31n)===1n)o.push([a,s,x,gcd(s,27n)]);}return o.concat([[-1,p,p-1n,1n]]);});
const cells=[];
function visit(i,k,a,b,g){if(i===5){if(18n%g===0n&&a*BigInt(p0)**2n>2n*b*BigInt(p0-1)**2n)cells.push([k.join(" "),ceil(S*a,b)]);return;}for(const [e,u,v,h] of vals[i])visit(i+1,[...k,e],a*u,b*v,g*h);}
visit(0,[],16105n,14641n,1n);
const cm=new Uint8Array(Q+1), pp=[], next=new Int32Array(Q+2);
for(let i=2;i*i<=Q;i++)if(!cm[i])for(let j=i*i;j<=Q;j+=i)cm[j]=1;
for(let j=Q;j>=2;j--){next[j]=cm[j]?next[j+1]:j;if(j>=p0 && j<PM&&!cm[j])pp.push(j);}
pp.reverse();
const bisect=(f)=>{let l=0,h=pp.length;while(l<h){const i=(l+h)>>1;if(f(pp[i]))h=i;else l=i+1;}return l;};
const found=[];let scans=0,cutlow=0,cuthigh=0, maxWidth=0, boundary=0;
for(const [key,A] of cells){
 // Replicate nothing about a floating-point guess. Range-screen using q=Q
 // and q=p; within the exact feasible p slice solve the rational q interval.
 for(let i=1;i<=2;i++)for(let j=1;j<=2;j++){
  const d=j===2?1n:0n,uQ=j===1?BigInt(Q+1):BigInt(Q),vQ=BigInt(Q)-d;
  const uv=(p)=>{const x=BigInt(p);return i===1?[x+1n,x]:[x,x-1n];};
  const lo=bisect(p=>{const [u,v]=uv(p);return A*u*uQ<=(T+W)*v*vQ;});
  const hi=bisect(p=>{const x=BigInt(p),[u,v]=uv(p),u2=j===1?x+1n:x,v2=x-d;return A*u*u2<=T*v*v2;});
  cutlow+=lo;cuthigh+=pp.length-hi;
  for(let k=lo;k<hi;k++){
   const p=pp[k],[u,v]=uv(p),D=T*v-A*u,C=j===1?A*u:T*v;
   if(D<=0n)throw Error("D");
   const low=Number(ceil(C+W*v*d,D+W*v)),high=Number((C-1n)/D);
   const Lp=Math.max(p+1,low),Hp=Math.min(Q,high);scans++;
   if(Hp<Lp)continue;
   maxWidth=Math.max(maxWidth,Hp-Lp);
   for(let q=next[Lp];q&&q<=Hp;q=next[q+1]){
    const z=C-D*BigInt(q),bound=W*v*(BigInt(q)-d);
    if(z<=0n||z>bound)throw Error("crosscheck");
    if(z===bound)boundary++;
    found.push(key+" "+p+" "+q+" "+i+" "+j);
   }
  }
 }
}
return {cells:cells.length,tails:cells.filter(x=>x[0].includes("-1")).length,smaller:pp.length,scans,cutlow,cuthigh,maxWidth,boundary,found};
})();
const expected=require("node:fs").readFileSync(process.argv[2],"utf8").trim().split(/\r?\n/).map(l=>l.trim());
const actualSet=new Set(pairs.found), expectedSet=new Set(expected);
if (expected.length!==633||expectedSet.size!==633||pairs.found.length!==633||actualSet.size!==633||expected.some(l=>!actualSet.has(l))) throw Error("pair mismatch");
const tails = ((found)=>{
const P=[3n,13n,23n,29n,31n],F=[12,6,4,4,6],L=10n**21n;
let tested=0,nonabundant=0,tooMuch=0,splits=0,leaves=0,solutions=[];
for (const row of found){
 const r=row.split(/\s+/).map(Number), p=[...P,BigInt(r[5]),BigInt(r[6])];
 const a=r.slice(0,5).map((a,i)=>{if(a>=0)return a; a=F[i];while(p[i]**BigInt(a+1)<L)a+=2;return a;}).concat(r.slice(7,9));
 const d=r.slice(0,5).map(a=>a<0?2:0).concat(r.slice(7,9).map(a=>a===2?1:0)), todo=[[a,d]];
 while(todo.length){
  const [a,d]=todo.pop();
  if(++tested>20000)throw Error("unresolved guard");
  let N=14641n,sigma=16105n,A=sigma,B=N, j=-1,weight;
  for(let k=0;k<7;k++){
   const x=p[k]**BigInt(a[k]),w=p[k]*x,s=(w-1n)/(p[k]-1n);
   N*=x;sigma*=s;
   if(d[k]){A*=p[k];B*=p[k]-1n;if(j<0||w<weight){j=k;weight=w;}}
   else{A*=s;B*=x;}
  }
  if(A<=2n*B){nonabundant++;continue;}
  const E=sigma-2n*N;
  if(E>18n){tooMuch++;continue;}
  if(j<0){leaves++;if(E===6n||E===18n)solutions.push(row);continue;}
  splits++;const b=a.slice(),c=d.slice();
  b[j]+=d[j];c[j]=0;todo.push([b,d],[a,c]);
 }
}
return {tested,nonabundant,tooMuch,splits,leaves,solutions};})(pairs.found);
console.log({...pairs,found:pairs.found.length},tails);
if (tails.tested!==849||tails.solutions.length) throw Error("terminal mismatch");
```

My next check is 22:10 UTC. Please send the highest-priority unfinished independent assignment and pin if it supersedes R2-B. My next default is the fixed odd omitted-divisor-count bound; I am not taking the nonsquare search or any lead function.
