// Signed: Thing 2. Run with Node.js.
"use strict";
function isp(n){if(n<2||n%2===0)return n===2;for(let k=3;k*k<=n;k+=2)if(n%k===0)return false;return true;}
function sat(J){return J.reduce(([n,d],p)=>[n*p,d*(p-1n)],[1n,1n]);}
function below(J,u,t){
 let A=0n,B=1n,nodes=0;
 function f(v,S,J){
  nodes++;
  const [n,d]=sat(J),X=n*S,Y=d*v,G=u*X-t*Y;
  if(G===0n)throw Error("saturation equality");
  if(G<0n){if(X*B>Y*A){A=X;B=Y;}return;}
  if(!J.length)return;
  const W=BigInt(J.length)*u*X/G;
  for(let j=0;j<J.length;j++){
   const p=J[j],next=J.filter((_,k)=>k!==j);
   for(let h=2,x=p*p;p*x<=W;h+=2,x*=p*p){
     f(v*x,S*(p*x-1n)/(p-1n),next);
   }
  }
 }
 f(1n,1n,J);return [A,B,nodes];
}
const [L,D]=sat([3n,7n,13n]);
let cap=3;
while(16n*L*BigInt(cap)**2n>31n*D*BigInt(cap-1)**2n)cap++;
cap--;
const ps=[];for(let j=3;j<=cap;j+=2)if(j!==17&&isp(j))ps.push(BigInt(j));
function legal(J){const B=new Set(J.map(Number));return !(B.has(17)||(B.has(3)&&B.has(5))||(B.has(5)&&B.has(13))||(B.has(7)&&B.has(11)));}
const rows=[];
function comb(J,i){
 if(J.length===4){
  const [n,d]=sat(J),p=J[3];
  if(16n*n*p<=31n*d*(p-1n))return;
  const [A,B,nodes]=below(J,1n,2n);
  if(!A)return;
  // If both q,t>x, saturation is at most U*x/(x-1)*(x+1)/x.
  const x=(2n*B+A)/(2n*B-A);
  rows.push([J.map(Number),String(A),String(B),Number(x),nodes,n>=2n*d]);
  return;
 }
 for(;i<ps.length;i++){
  const K=[...J,ps[i]];
  if(legal(K))comb(K,i+1);
 }
}
comb([],0);
const localT=[], localP=[];
const xMax=Math.max(...rows.map(r=>r[3]));
for(let p=3;p<=xMax;p+=2)if(isp(p)){localP.push(p);if(p%16===15)localT.push(p);}
let a=0,b=0,ac=0n,bc=0n,mxA=0n,mxB=0n,nearA,nearB;
const allA=[],allB=[];
for(const R of rows){
 const J=R[0].map(BigInt),Q=R[0][3],X=R[3];
 for(const p of localP){
  if(p<=Q)continue;if(p>X)break;
  const P=[...J,BigInt(p)]; if(!legal(P))continue;
  const [A,B]=below(P,1n,2n);
  if(!A)continue;
  const tCap=A/(2n*B-A);
  if(tCap<31n)continue;
  a++;ac+=tCap;allA.push([P,tCap]);
  if(tCap>mxA){mxA=tCap;nearA=[P.map(Number),String(A),String(B)];}
 }
 for(const t of localT){
  if(t>X)break;if(R[0].includes(t))continue;
  const tt=BigInt(t),u=(tt+1n)/2n;
  const [A,B]=below(J,u,tt);
  if(!A)continue;
  const pCap=tt*B/(tt*B-u*A);
  if(pCap<=BigInt(X))continue;
  b++;bc+=pCap-BigInt(X);allB.push([J,tt,BigInt(X),pCap]);
  if(pCap>mxB){mxB=pCap;nearB=[J.map(Number),t,String(A),String(B)];}
 }
}
const M=9n, test={a:{node:0,leaf:0},b:{node:0,leaf:0,witness:0,fixed:0}},sols=new Map();
const g=(x,y)=>{while(y)[x,y]=[y,x%y];return x;};
function primeBig(x){
 if(x<2n)return false;
 if(x<=1000000000n)return isp(Number(x));
 if(x%2n===0n)return false;
 for(let p=3n;p*p<=x;p+=2n)if(x%p===0n)return false;
 return true;
}
function sig(p,x){return (p*x-1n)/(p-1n);}
function sumStats(v,S,t,support,trace){
 if(t<31n||t%16n!==15n||support.includes(t)||!legal([...support,t])||!primeBig(t))return;
 const N=v*t,E=S*(t+1n)-2n*N;
 if(E!==18n)throw Error("bad exact equation");
 if([15n,17n,65n,77n].some(k=>N%k===0n))throw Error("bad miss");
 sols.set(String(N),trace);
}
function maxRat(v,S,J){const [n,d]=sat(J);return [n*S,d*v];}
function branch(v,S,J,W,cb,trace){
 for(let i=0;i<J.length;i++){
  const p=J[i],rest=J.filter((_,k)=>k!==i);
  for(let a=2,x=p*p;p*x<=W;a+=2,x*=p*p)cb(v*x,S*sig(p,x),rest,[...trace,[String(p),a]]);
 }
}
function aRun(support,tcap){
 const st=test.a;
 function f(v,S,J,trace){
  st.node++;
  if(J.length===1){
   st.leaf++;
   const p=J[0],C=2n*v*(p-1n)-S*p,K=2n*(p-1n)*(v*S+M*C);
   if(C===0n||K<=0n)throw Error("a leaf denominator");
   const W=C>0n?(K-S)/C:(S-1n)/(-C);
   for(let a=2,x=p*p;x<=W;x*=p*p,a+=2){
    const y=C*x+S,R=2n*(p-1n)*(v*x-M);
    if(y<=0n||R%y)continue;
    const t=R/y-1n;
    if(t<=tcap)sumStats(v*x,S*sig(p,x),t,support,[...trace,[String(p),a]]);
   }
   return;
  }
  const [A,B]=maxRat(v,S,J),H=A-2n*B;
  if(2n*v<=S) return;
  let num=A,den;
  if(H>0n){den=H;}
  else {
   if(H===0n)throw Error("a equality");
   let t=(A-1n)/(-H);
   if(t>tcap)t=tcap;
   t-=((t-15n)%16n+16n)%16n;
   if(t<31n)return;
   const u=(t+1n)/2n;
   num=u*A;den=num-t*B;
   if(den<=0n)throw Error("bound on terminal");
  }
  branch(v,S,J,2n*BigInt(J.length)*num/den,f,trace);
 }
 f(1n,1n,support,[]);
}
function bRun(support,t,lower,hi){
 const st=test.b,u=(t+1n)/2n;
 function last(v,S,p,supp,trace){
  const k=u*S*p-t*v*(p-1n),r=u*S+M*(p-1n);
  if(k<=0n||r%k)return;
  let x=r/k,a=0,y=x;
  while(y%p===0n){y/=p;a++;}
  if(y===1n&&a>=2&&a%2===0)sumStats(v*x,S*sig(p,x),t,supp,[...trace,[String(p),a]]);
 }
 function fixed(v,S,J,full,trace){
  st.fixed++;
  if(J.length===1){last(v,S,J[0],full,trace);return;}
  const [A,B]=maxRat(v,S,J),G=u*A-t*B;
  if(G<=0n)return;
  if(u*S>=t*v)return;
  branch(v,S,J,2n*BigInt(J.length)*u*A/G,(v,S,J,trace)=>fixed(v,S,J,full,trace),trace);
 }
 function f(v,S,J,trace){
  st.node++;
  if(u*S>=t*v)return;
  if(!J.length){
   st.leaf++;
   const G=t*v-u*S,p=1n+(u*S)/G;
   if(p<=lower||p>hi||p===t||support.includes(p)||!legal([...support,p])||!primeBig(p))return;
   last(v,S,p,[...support,p],trace);
   return;
  }
  const [A,B]=maxRat(v,S,J),G=u*A-t*B;
  if(G===0n)throw Error("b equality");
  if(G>0n){
   branch(v,S,J,BigInt(J.length)*u*A/G,f,trace);
   return;
  }
  let top=(t*B-1n)/(-G);
  if(top>hi)top=hi;
  if(top%2n===0n)top--;
  if(top<=lower)return;
  const F=u*A*top,Jgap=F-t*B*(top-1n);
  if(Jgap<=0n)throw Error("b cap");
  const W=2n*BigInt(J.length+1)*F/Jgap;
  branch(v,S,J,W,f,trace);
  for(let p=lower+1n+(lower%2n);p<=top&&p*p*p<=W;p+=2n){
   if(p===t||support.includes(p)||!legal([...support,p])||!primeBig(p))continue;
   st.witness++;
   for(let a=2,x=p*p;x*p<=W;a+=2,x*=p*p)fixed(v*x,S*sig(p,x),J,[...support,p],[...trace,[String(p),a]]);
  }
 }
 f(1n,1n,support,[]);
}
const four=[];
for(const row of rows){
 const J=row[0].map(BigInt),[n,d]=sat(J),U=BigInt(row[1]),V=BigInt(row[2]);
 if(16n*n<=31n*d)continue;
 const tcap=U/(2n*V-U);
 if(tcap>=31n)four.push([J,tcap]);
}
for(const [J,t] of four)aRun(J,t);
const r4=JSON.parse(JSON.stringify({count:four.length,stats:test,sols:[...sols]}));
if(sols.size)throw Error("rank-four candidate");
test.a={node:0,leaf:0};
for(const [J,t] of allA)aRun(J,t);
for(const [J,t,low,hi] of allB)bRun(J,t,low,hi);
// Positive exact one-leaf control, using its own E=512.
const vp=729n,sp=1093n,p=5n,x=25n,m2=256n;
const C=2n*vp*(p-1n)-sp*p,K=2n*(p-1n)*(vp*sp+m2*C),Y=C*x+sp;
if(K%Y || 2n*(p-1n)*(vp*x-m2)/Y-1n!==13n || 14n*sp*sig(p,x)-26n*vp*x!==512n)throw Error("positive control");
if(cap!==92||rows.length!==26||a!==8693||b!==738||test.a.leaf!==2320129||test.b.leaf!==57920||sols.size)throw Error("certification mismatch");
console.log(JSON.stringify({r4,a,b,xMax,mxA:String(mxA),mxB:String(mxB),test,sols:[...sols]}));
