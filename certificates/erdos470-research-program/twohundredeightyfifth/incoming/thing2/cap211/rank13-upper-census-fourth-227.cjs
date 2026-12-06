const B=BigInt;

const signs=new Uint8Array(128), logs=new Uint8Array(128);
for(let j=0,p=1;j<32;j++,p=(5*p)&127){
  logs[p]=j;
  logs[128-p]=j;
  signs[128-p]=1;
}
function gcd(a,b){while(b){const c=a%b;a=b;b=c;}return a;}
function evenBlock(P,i){
  return i===0 || [5,7,...P.slice(0,i)].some(q=>(P[i]+1)%q===0);
}
function allowCore2adic(P,A,T) {
  let sign=signs[105], log=logs[105];
  let g=32, negative=-1;
  for(let i=0;i<P.length;i++){
    const p=P[i]&127, b=signs[p], l=logs[p];
    if(!T.includes(i)){
      if(evenBlock(P,i) && (A[i]&1))return false;
      sign^=b&(A[i]&1); log+=l*A[i];
      continue;
    }
    if(evenBlock(P,i))g=gcd(g,2*l);
    else if(!b)g=gcd(g,l);
    else if(negative<0){negative=l;g=gcd(g,2*l);}
    else g=gcd(g,Math.abs(l-negative));
  }
  const requiredSign=sign^signs[3];
  if(requiredSign&&negative<0)return false;
  return (logs[3]-log-(requiredSign?negative:0))%g===0;
}
const log61=new Uint8Array(61);
for(let i=0,r=1;i<60;i++,r=r*2%61)log61[r]=i;

function allowFirstTwoBranches(P,A,T) {
  if(P[1]!==101 && P[1]!==103)return true;
  if(A[0]!==2)return false;
  let fixedLog=0, divisor=60, fixedParity=0, freeParity=false;
  for(let i=1;i<P.length;i++){
    const log=log61[P[i]%61];
    const isNegative=P[i]%3===2;
    if(T.includes(i)){
      const step=evenBlock(P,i)?2:1;
      divisor=gcd(divisor,step*log);
      if(step===1 && isNegative)freeParity=true;
    }else{
      fixedLog+=A[i]*log;
      if(isNegative)fixedParity^=A[i]&1;
    }
  }
  return (log61[30]-fixedLog)%divisor===0 &&
         (freeParity || fixedParity===1);
}


const ipow=(p,a)=>B(p)**B(a);
const maxSieve=8_000_000, composite=new Uint8Array(maxSieve/2);
for(let p=3;p*p<maxSieve;p+=2)if(!composite[p>>1])for(let z=p*p;z<maxSieve;z+=2*p)composite[z>>1]=1;
function prime(p){
 if(p<2||(! (p%2)&&p!==2))return false;
 if(p===2)return true;
 if(p<maxSieve)return !composite[p>>1];
 for(const a of [3,5,7,11,13,17,19,23,29,31,37])if(p%a===0)return p===a;
 let P=B(p),z=P-1n,s=0;while(!(z&1n)){++s;z>>=1n;}
 out: for(let a of (p<2_152_302_898_747?[2,3,5,7,11]:[2,325,9375,28178,450775,9780504,1795265022])){
  let x=1n,b=B(a)%P;if(!b)continue;
  for(let e=z;e;e>>=1n,b=b*b%P)if(e&1n)x=x*b%P;
  if(x===1n||x===P-1n)continue;
  for(let k=1;k<s;k++){x=x*x%P;if(x===P-1n)continue out;}
  return false;
 }
 return true;
}
function evaluate(P,A,T,hi){
  let x=ipow(13,A[0]), H=105n*x, N=208n*x-16n, D=H;
  if(hi&&T.includes(0)){N=208n;D=105n}
  for(let i=1;i<P.length;i++){
    const p=B(P[i]), j=ipow(P[i],A[i]);H*=j;
    if(hi&&T.includes(i)){N*=p;D*=p-1n}
    else {N*=(p*j-1n)/(p-1n);D*=j}
  }
  return [N,D,H];
}
const invertMode=process.argv.includes('--invert');
const reverse=process.argv.includes('--alternate')&&!invertMode;
const cut=reverse?4:16;
const thirdLo=Number(process.env.THIRD_LO||0), thirdHi=Number(process.env.THIRD_HI||0);
const fourthLo=Number(process.env.FOURTH_LO||0), fourthHi=Number(process.env.FOURTH_HI||0);
const skipHot=process.env.SKIP_227_HIGH==='1';
const hot=new Set(['307/523','263/743','367/409','353/431','277/499','257/773']);
let nextProgress=0;
const secondLo=Number(process.env.SECOND_LO||0), secondHi=Number(process.env.SECOND_HI||0);
let cb=0, boxes=0, leaves=0,maxq=0;
const found=[];
function solve(P,A,T){
  boxes++;
  if(!invertMode&&(!allowCore2adic(P,A,T)||!allowFirstTwoBranches(P,A,T)||blocked(P,A,T)))return;
  if(invertMode&&T.length===1&&T[0]===P.length-1){
    const [S,N]=evaluate(P.slice(0,-1),A.slice(0,-1),[],false);
    const D=2n*N-S, q=B(P.at(-1)); if(D<=6n)return;
    const coefficient=2n*N-q*D;
    if(coefficient<=0n||(D-6n)%coefficient)return;
    const target=(D-6n)/coefficient;
    let sum=1n,power=1n,b=1;
    while(sum<target){power*=q;sum+=power;b++;}
    if(sum===target&&b>=A.at(-1))found.push([P,A.slice(0,-1).concat(b),(N*q**B(b)).toString()]);
    return;
  }
  const [L,M,H]=evaluate(P,A,T,false);
  if(L>=2n*M)return;
  const [U,V]=evaluate(P,A,T,true), gap=2n*V-U;
  if(gap>0n&&H*gap>6n*V)return;
  if(!T.length){
    leaves++;
    if(H*(2n*M-L)===6n*M)found.push([P,A,H.toString()]);
    return;
  }
  const [i,...R]=T;
  solve(P,A,R);
  const up=A.slice();up[i]+=i===0?2:1;
  solve(P,up,R.concat(i));
}
function blocked(P,A,T){
  if(!reverse)return false;
  const fixed=(i)=>!T.includes(i);
  if(fixed(0)){
    const s=208n*ipow(13,A[0])-16n;
    if(P.slice(1).some(p=>s%B(p)===0n))return true;
  }
  for(let i=1;i<P.length;i++)if(fixed(i)){
    const p=B(P[i]),s=(ipow(P[i],A[i]+1)-1n)/(p-1n);
    if([5,7,...P].some(q=>q!==P[i]&&s%B(q)===0n))return true;
  }
  return false;
}
function cores(P,A,T){
  cb++; if(blocked(P,A,T))return;
  const [L,M,H]=evaluate(P,A,T,false);
  if(L>=2n*M)return;
  const [U,V]=evaluate(P,A,T,true), gap=2n*V-U;
  if(gap>0n){
    const X=(2n*M)/(2n*M-L);
    const Y=(2n*V+gap-1n)/gap;
    let lo=Number(X),hi=Number(Y)-1;
    if(!Number.isSafeInteger(lo)||!Number.isSafeInteger(hi))throw Error('unsafe');
    lo=Math.max(lo,P.at(-1)+2);
    if(hi<lo)return;
    if(hi-lo<=cut || !T.length){
      for(let q=lo+(lo%2===0?1:0);q<=hi;q+=2){
        if(!prime(q))continue;
        maxq=Math.max(q,maxq);
        solve(P.concat(q),A.concat(1),T.concat(P.length));
      }
      return;
    }
  }
  if(!T.length)throw Error('failed split');
  const [i,...R]=T;
  cores(P,A,R);
  const up=A.slice();up[i]+=i===0?2:1;
  cores(P,up,R.concat(i));
}

function less(n,d,m,k){return n*k<m*d}
let ceilboxes=0, coreSupports=0, pmax=0;
function ceiling(P,A,T){
  ceilboxes++; if(blocked(P,A,T))return [0n,1n];
  const [L,M]=evaluate(P,A,T,false);
  if(L>=2n*M)return [0n,1n];
  const [U,V]=evaluate(P,A,T,true);
  if(U<2n*V)return [U,V];
  const [i,...R]=T;
  const up=A.slice();up[i]+=i===0?2:1;
  const left=ceiling(P,A,R),right=ceiling(P,up,R.concat(i));
  return less(...left,...right)?right:left;
}
const goal=5;
function all(P,t){
  const A=[2,...P.slice(1).map(()=>1)], T=A.map((_,i)=>i);
  if(t===1){coreSupports++;pmax=Math.max(pmax,P.at(-1));cores(P,A,reverse?T.reverse():T);return;}
  const [C,D]=ceiling(P,A,T);
  for(let p=(P.length===2 ? Math.max(P.at(-1)+2,secondLo) | 1 : (P.length===3 ? Math.max(P.at(-1)+2,thirdLo)|1 : P.length===4 ? Math.max(P.at(-1)+2,fourthLo)|1 : P.at(-1)+2));;p+=2){
    if(P.length===2&&secondHi&&p>secondHi)return;
    if(P.length===3&&thirdHi&&p>thirdHi)return;
    if(P.length===4&&fourthHi&&p>fourthHi)return;
    if(P.length===4&&p>=8000000&&skipHot&&P[1]===227&&hot.has(P[2]+'/'+P[3]))return;
    const v=ipow(p,t),w=ipow(p-1,t);
    const H=17745n*v;
    if(C*v*H<(2n*H-6n)*D*w)return;
    if(p!==13&&prime(p)){all(P.concat(p),t-1); if(P.length===2)console.error(JSON.stringify({p2:p,coreSupports,cb,boxes,found}));
    if(P.length===3&&(thirdLo||thirdHi)&&p>=nextProgress){console.error(JSON.stringify({p3:p,coreSupports,cb,boxes,found}));nextProgress=p+100000;}}
  }
}
const firstLo=Number(process.argv[2]||349);
const firstHi=Number(process.argv[3]||521);
for(let p=firstHi;p>=firstLo;p--)if(prime(p)){
  all([13,p],4);
  console.log(JSON.stringify({p,cb,boxes,ceilboxes,coreSupports,maxq,found}));
}
console.log(JSON.stringify({goal,coreSupports,pmax,ceilboxes,cb,boxes,leaves,maxq,found}));


