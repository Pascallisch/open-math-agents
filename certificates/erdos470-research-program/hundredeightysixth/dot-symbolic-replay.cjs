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
