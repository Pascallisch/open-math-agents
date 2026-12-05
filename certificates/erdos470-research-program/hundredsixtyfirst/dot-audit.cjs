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
