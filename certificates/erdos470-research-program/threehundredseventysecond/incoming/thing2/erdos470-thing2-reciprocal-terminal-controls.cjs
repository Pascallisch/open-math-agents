"use strict";
// Place the reciprocal-terminal helper next to this file and run under Node.
const {gcd,kthRoot,sigma,power,evenTerminalGate,equalPowerTerminalBand,
  terminalQuotient,reciprocalTerminalPlan,scanReciprocal}=require("./erdos470-thing2-reciprocal-terminal.cjs");
const OUTPUT=x=>console.log(JSON.stringify(x,null,2));
(function heightControls(){

function mod(x,m){return (x%m+m)%m;}
function inverse(a,m){let r=m,b=mod(a,m),u=0n,v=1n;while(b){const q=r/b;[r,b]=[b,r-q*b];[u,v]=[v,u-q*v];}if(r!==1n)throw Error("Not invertible");return mod(u,m);}
let seed=0xe02788af;
function rand(){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed;}
function literal(t,s,k,lo,hi,L,H){
 const xa=kthRoot(L/(3n*t),k)+1n,xb=kthRoot(H/(3n*t),k);
 const allowed=[];
 if(xa>xb)return allowed;
 for(let u=lo+(lo%2n===0n?1n:0n);u<=hi;u+=2n){
  const U=power(u,k),S=s*sigma(u,k);
  if(t*U<=S)continue;
  const v=u+2n;
  if(t*U*power(v,k)-S*sigma(v,k)>1n||u*v>xb)continue;
  const at=x=>{
   const vv=power(u,k);
   const p=sigma(x/u,k);
   let scaled=0n;
   for(let i=0;i<=k;i++)scaled+=power(x,i)*power(u,k-i);
   return (t*power(x,k)-1n)*vv-S*scaled;
  };
  if(at(xb)>=0n&&(u*v>=xa||at(xa)<=0n))allowed.push(String(u));
 }
 return allowed;
}
let planted=0, checked=0, liveWindows=0, subcases=0, exclusion=0;
for(let k=2;k<=6;k++){
 for(let i=0;i<1800;i++){
  const u=BigInt(3+2*(rand()%251)),v=u+2n+2n*BigInt(rand()%500);
  const X=power(u*v,k),S=sigma(u,k)*sigma(v,k);
  if(gcd(X,S)!==1n)continue;
  let s=mod(-inverse(S,X),X);
  if(s%2n===1n)s+=X;
  s+=2n*X*BigInt(rand()%4);
  const t=(s*S+1n)/X;
  if(t<=s||gcd(t,s)!==1n)throw Error("Bad plant");
  const H=3n*t*X,rad=H/BigInt(3+rand()%10);
  for(const [L,M,positive] of [[H-rad,H,true],[H,H+rad,false],[H-rad,H-1n,false]]){
   const lo=u-(u>13n?10n:0n),hi=u+1n+BigInt(rand()%120);
   const W=equalPowerTerminalBand(t,s,k,lo,hi,L,M);
   const expected=literal(t,s,k,lo,hi,L,M);
   const actual=[];
   if(W)for(let q=W.lo;q<=W.hi;q+=2n)actual.push(String(q));
   if(expected.join(",")!==actual.join(",")||(positive&&!actual.includes(String(u)))||(!positive&&actual.includes(String(u))))throw Error("Different band endpoint");
   checked+=expected.length;liveWindows++;if(!expected.length)exclusion++;
  }
  if(!evenTerminalGate(t,s,k,k,[s]))throw Error("Even power gate lost a true pair");
  planted++;
 }
}
OUTPUT({planted,liveWindows,checked,exclusion});

})();
(function inverseControls(){

function mod(x,m){return (x%m+m)%m;}
function inverse(a,m){let r=m,b=mod(a,m),u=0n,v=1n;while(b){const q=r/b;[r,b]=[b,r-q*b];[u,v]=[v,u-q*v];}if(r!==1n)throw Error("Not invertible");return mod(u,m);}
let seed=0xe02788af;
function rand(){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed;}

let plants=0,forward=0,reverse=0,direct=0,inverseCases=0,positions=0,strict=0;
for(let a=1;a<=5;a++)for(let b=1;b<=5;b++)for(let z=0;z<210;z++){
 const u=BigInt(3+2*(rand()%300)),v=BigInt(3+2*(rand()%400));
 if(u===v||gcd(u,v)!==1n)continue;
 const W=power(u,a)*power(v,b),B=sigma(u,a)*sigma(v,b);
 if(gcd(W,B)!==1n)continue;
 let s=mod(-inverse(B,W),W);if(s%2n===1n)s+=W;
 s+=2n*W*BigInt(rand()%16);
 const t=(s*B+1n)/W;
 if(terminalQuotient(t,s,u,a)!==v||terminalQuotient(t,s,v,b)!==u)throw Error("Quotient inverse failure");
 const ordered=u<v&&z%2===0;
 const lo=u-2n*BigInt(rand()%Number(u/2n)),hi=u+2n*BigInt(rand()%250),uLo=lo>=3n?lo:3n;
 const minV=v-2n*BigInt(rand()%Number(v/2n)),maxV=v+2n*BigInt(rand()%250),vLo=minV>=3n?minV:3n;
 const p=reciprocalTerminalPlan(t,s,a,b,uLo,hi,vLo,maxV,ordered);
 if(!p.raw||u<p.lo||u>p.hi)throw Error("Planted pair escaped bounds");
 let optimum=p.raw;
 for(let x=p.lo;x<=p.hi;x+=2n){
  const l=terminalQuotient(t,s,p.hi,a),h=terminalQuotient(t,s,x,a),f=l%2n?l:l+1n;
  const count=f>h?0n:(h-f)/2n+1n;
  const cost=(x-p.lo)/2n+count;
  if(cost<optimum)optimum=cost;
 }
 if(optimum!==p.direct+p.inverse)throw Error("Split differs from exhaustive minimum");
 if(p.pure>optimum)strict++;
 const H=3n*t*W;
 let found=false;
 scanReciprocal(t,s,a,b,p,{ordered,minV:vLo,maxV,minHeight:H-1n,maxHeight:H},(x,y,arm)=>{
  if(x===u&&y===v){found=true;if(arm==="direct")direct++;else inverseCases++;}
 });
 if(!found)throw Error("Planted pair lost");
 plants++;if(u<v)forward++;else reverse++;
 positions+=Number(p.raw);
}
OUTPUT({plants,forward,reverse,direct,inverseCases,positions,strict});

})();
