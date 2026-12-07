"use strict";
const N=351351, E=18, p=3, a=3, M=13013;
function divisors(n) {
  const d = [];
  for(let r=1;r*r<=n;r++)if(n%r===0){d.push(r);if(r*r!==n)d.push(n/r);}
  return d.sort((x,y)=>x-y);
}
const D=divisors(N), sig=D.reduce((x,y)=>x+y,0);
if(sig-2*N!==E||[3,7,11,13].some(r=>divisors(N/r).reduce((x,y)=>x+y,0)>=2*N/r))throw Error("input");
const eligible=D.filter(d=>d<=E);
const solutions=[];
for(let mask=0;mask<2**eligible.length;mask++){
  const subset=eligible.filter((_,i)=>(mask>>i)&1);
  if(subset.reduce((x,y)=>x+y,0)===E)solutions.push(subset);
}
function sums(values){
  let reachable=new Set([0]);
  for(const d of values)for(const s of [...reachable])reachable.add(s+d);
  return reachable;
}
const u=E/p;
const A=[...sums(eligible.filter(d=>d%p===0).map(d=>d/p))].sort((x,y)=>x-y);
const core=sums(eligible.filter(d=>d%p!==0));
const B=Array.from({length:u+1},(_,x)=>x).filter(t=>core.has(E-p*t));
const overlap=A.filter(t=>B.includes(t));
const S=divisors(M).reduce((x,y)=>x+y,0);
const carries=[0];
for(let j=0;j<a;j++)carries.push((carries.at(-1)+S-(j===0?E:0))/p);
if(JSON.stringify(solutions)!=="[[7,11]]"||A.length+B.length-u-1!==0||JSON.stringify(overlap)!=="[0]"||carries.at(-1)!==2*M-S)throw Error("certificate");
console.log(JSON.stringify({N,E,eligible,solutions,A,B,overlap,carries,divisors:D.length,
  collisionBound:String(2n**BigInt(D.length-1)-BigInt(N+E+1))}));

