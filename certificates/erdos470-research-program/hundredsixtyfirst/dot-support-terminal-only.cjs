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

const pinned=require("node:fs").readFileSync(process.argv[2],"utf8").trim().split(/\r?\n/);
if(pinned.length!==633 || new Set(pinned).size!==633)throw Error("pinned rows");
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
return {tested,nonabundant,tooMuch,splits,leaves,solutions};})(pinned);
console.log(tails);
if(tails.tested!==849 || tails.solutions.length)throw Error("tail mismatch");
