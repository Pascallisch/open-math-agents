"use strict";

// This exact normalized deficiency-six helper assumes t>s>0 and the
// equality t*u^a*v^b - s*sigma(u^a)*sigma(v^b)=1.
// A deficient fixed prefix and distinct odd terminal bases are required.
// scanReciprocal determines integral pairs; enforce caller primality and
// every additional rank or support condition before accepting a witness.


function gcd(a,b){while(b)[a,b]=[b,a%b];return a;}
function power(u,b){return u**BigInt(b);}
function sigma(u,b){
 let S=1n;
 for(let i=0;i<b;i++)S=1n+u*S;
 return S;
}
function jacobi(a,n){
 if(n<=0n||n%2n===0n)throw Error("Jacobi modulus must be positive odd");
 a=(a%n+n)%n;
 let sign=1;
 while(a){
  while(!(a%2n)){
   a/=2n;
   const r=n%8n;if(r===3n||r===5n)sign=-sign;
  }
  [a,n]=[n,a];
  if(a%4n===3n&&n%4n===3n)sign=-sign;
  a%=n;
 }
 return n===1n?sign:0;
}
function evenTerminalGate(t,s,a,b,knownComponents=[]){
 if(a%2||b%2)return true;
 if(gcd(t,s)!==1n)return false;
 let odd=s,two=1n;
 while(odd%2n===0n){odd/=2n;two*=2n;}
 let powerTwo=4n,A=a,B=b;
 while(A%2===0&&B%2===0){powerTwo*=2n;A/=2;B/=2;}
 const modulus=two<powerTwo?two:powerTwo;
 if(t%modulus!==1n%modulus||jacobi(t,odd)!==1)return false;
 for(let n of knownComponents){
  while(n%2n===0n&&n>0n)n/=2n;
  if(n>1n && odd%n===0n && jacobi(t,n)!==1)return false;
 }
 return true;
}
function kthRoot(n,k){
 if(n<2n||k===1)return n;
 let lo=1n,hi=1n<<BigInt(Math.ceil(n.toString(2).length/k));
 while(hi-lo>1n){
  const m=(lo+hi)/2n;
  if(power(m,k)<=n)lo=m;else hi=m;
 }
 return lo;
}
function firstTrue(lo,hi,ok){
 if(ok(lo))return lo;
 while(hi-lo>1n){const m=(lo+hi)/2n;if(ok(m))hi=m;else lo=m;}
 return hi;
}
function lastTrue(lo,hi,ok){
 if(ok(hi))return hi;
 while(hi-lo>1n){const m=(lo+hi)/2n;if(ok(m))lo=m;else hi=m;}
 return lo;
}
function equalPowerTerminalBand(t,s,k,lo,hi,minHeight,maxHeight){
 if(!(t>s&&s>0n&&lo>=3n&&Number.isSafeInteger(k)&&k>=2&&0n<=minHeight&&minHeight<=maxHeight))throw Error("Bad equal-height scope");
 const upper=kthRoot(maxHeight/(3n*t),k);
 const lower=kthRoot(minHeight/(3n*t),k)+1n;
 if(lower>upper)return null;
 if(lo%2n===0n)lo++;
 if(hi%2n===0n)hi--;
 // Require u(u+2) <= Xmax before any expensive arithmetic.
 const size=kthRoot(upper+1n,2)-1n;
 if(hi>size)hi=size%2n?size:size-1n;
 if(lo>hi)return null;
 const allowsDeficient=u=>t*power(u,k)>s*sigma(u,k);
 const U0=i=>lo+2n*i;
 const w=(hi-lo)/2n;
 if(!allowsDeficient(hi))return null;
 lo=U0(firstTrue(0n,w,i=>allowsDeficient(U0(i))));
 const U1=i=>lo+2n*i;
 // The real terminal root must be at least u+2.
 const order=u=>t*power(u*(u+2n),k)-s*sigma(u,k)*sigma(u+2n,k)<=1n;
 if(!order(lo))return null;
 hi=U1(lastTrue(0n,(hi-lo)/2n,i=>order(U1(i))));
 function signAt(u,X){
  let result=1n, U=1n;
  for(let a=0;a<k;a++){U*=u;result=result*X+U;}
  return (t*power(X,k)-1n)*U-s*sigma(u,k)*result;
 }
 const upperOK=u=>signAt(u,upper)>=0n;
 const lowerOK=u=>u*(u+2n)>=lower||signAt(u,lower)<=0n;
 if(!upperOK(hi)||!lowerOK(lo))return null;
 const base=lo;
 const U=i=>base+2n*i;
 const n=(hi-lo)/2n;
 const a=firstTrue(0n,n,i=>upperOK(U(i)));
 const b=lastTrue(0n,n,i=>lowerOK(U(i)));
 if(a>b)return null;
 return {lo:U(a),hi:U(b),upperProduct:upper,lowerProduct:lower};
}

function terminalQuotient(t,s,u,e){
 const T=t*power(u,e),A=T-s*sigma(u,e);
 return A<=0n?null:T/A;
}
function reciprocalTerminalPlan(t,s,a,b,lo,hi,minV,maxV,ordered=true){
 if(!(t>s&&s>0n&&lo>=3n&&minV>=3n&&Number.isSafeInteger(a)&&Number.isSafeInteger(b)&&a>=1&&b>=1))throw Error("Bad reciprocal scope");
 const empty={lo,hi:lo-1n,direct:0n,inverse:0n,first:0n,cutoff:lo-2n,pure:0n};
 if(lo%2n===0n)lo++;
 if(hi%2n===0n)hi--;
 if(minV%2n===0n)minV++;
 if(maxV%2n===0n)maxV--;
 if(lo>hi||minV>maxV)return empty;
 const T=u=>t*power(u,a);
 const A=u=>T(u)-s*sigma(u,a);
 const project=u=>T(u)/A(u);
 const U=i=>lo+2n*i;
 const n=(hi-lo)/2n;
 const starts=i=>{const u=U(i),d=A(u);return d>0n&&T(u)<(maxV+1n)*d;};
 if(!starts(n))return empty;
 const end=U(firstTrue(0n,n,starts));
 lo=end;
 const ends=i=>{
  const u=U(i),v=project(u);
  return v>=minV&&(!ordered||v>=u+2n);
 };
 const rawHi=(hi-lo)/2n;
 if(!ends(0n))return empty;
 hi=U(lastTrue(0n,rawHi,ends));
 const w=(hi-lo)/2n+1n;
 const interval=(l,h)=>{
  if(l>h)return {first:0n,count:0n};
  let first=project(h),last=project(l);
  if(first%2n===0n)first++;
  if(last%2n===0n)last--;
  return {first,count:first>last?0n:(last-first)/2n+1n};
 };
 const total=interval(lo,hi);
 const pure=w<total.count?w:total.count;
 const steep=u=>T(u)*A(u+2n)-T(u+2n)*A(u)>=2n*A(u)*A(u+2n);
 let cut=lo-2n;
 if(w>1n&&steep(lo))cut=U(lastTrue(0n,w-2n,i=>steep(U(i))));
 let best={direct:0n,inverse:total.count,first:total.first,cutoff:lo-2n};
 for(const c of [cut,cut+2n,hi]){
  if(c<lo||c>hi)continue;
  const d=(c-lo)/2n+1n, inv=interval(c+2n,hi);
  if(d+inv.count<best.direct+best.inverse)best={direct:d,inverse:inv.count,first:inv.first,cutoff:c};
 }
 return {lo,hi,raw:w,pure,plainInverse:total.count,...best};
}
function scanReciprocal(t,s,a,b,plan,{ordered=true,minV,maxV,minHeight,maxHeight},visit){
 function test(u,v,mode){
  if(u<plan.lo||u>plan.hi||v===null||v%2n===0n||v<minV||v>maxV||u===v||(ordered&&v<u+2n))return;
  const product=power(u,a)*power(v,b),H=3n*t*product;
  if(H<=minHeight||H>maxHeight)return;
  if(t*product-s*sigma(u,a)*sigma(v,b)===1n)visit(u,v,mode);
 }
 for(let u=plan.lo;u<=plan.cutoff;u+=2n)test(u,terminalQuotient(t,s,u,a),"direct");
 for(let i=0n;i<plan.inverse;i++){
  const v=plan.first+2n*i,u=terminalQuotient(t,s,v,b);
  if(u===null||u%2n===0n||u<=plan.cutoff)continue;
  test(u,v,"inverse");
 }
}

module.exports = { gcd, power, sigma, jacobi, evenTerminalGate, kthRoot, firstTrue,
  lastTrue, equalPowerTerminalBand, terminalQuotient, reciprocalTerminalPlan, scanReciprocal };
