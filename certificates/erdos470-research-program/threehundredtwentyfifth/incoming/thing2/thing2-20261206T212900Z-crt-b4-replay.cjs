// Exact b=4 replay of the R318 all-singleton case above the signed H0.
// Run with Node.js. Pass --audit to repeat with a different residue partition.

function gcd(a,b){while(b)[a,b]=[b,a%b];return a;}
function mod(a,m){return (a%m+m)%m;}
function inv(a,m){a=mod(a,m);let x=0n,y=1n,r=m;while(a){const v=r/a;[r,a]=[a,r-v*a];[x,y]=[y,x-v*y];}return r===1n?mod(x,m):null;}
function hs(n){if(n<2n)return n;let x=1n<<BigInt(Math.ceil(n.toString(2).length/2));for(;;){const y=(x+n/x)/2n;if(y>=x)return x;x=y;}}
function cap(P,Q,r){let lo=1n,hi=2n;if(104n*Q>=105n*P)return 0;const ok=p=>104n*Q*(p+1n)**BigInt(r)>105n*P*p**BigInt(r);while(ok(hi))hi*=2n;while(hi-lo>1n){const p=(lo+hi)/2n;if(ok(p))lo=p;else hi=p;}return Number(lo);}
const stop=4_000_000;
const c=new Uint8Array(stop/2+1);
const primes=[];
for(let p=3;p*p<=stop;p+=2)if(!c[p>>1])for(let q=p*p;q<=stop;q+=2*p)c[q>>1]=1;
for(let p=101;p<=stop;p+=2)if(!c[p>>1]&&p%5!==4&&p%7!==6&&p%13!==12)primes.push(p);
const minHeight=3n*10n**32n,need=hs(6n*minHeight)+1n,b=4n,x=169n**b,w=13n*x-1n;
const kHeight=(minHeight/x-39n)/w+1n;
let total=0,valid=0,oldNonempty=0,fineNonempty=0,oldWide=0,newWide=0;
const records=[];
function checkBranch(p,q,r,kind,m,C,M,S,d,z,zmax,extra,CRTold,CRT){
 let lo=S/d+1n;if(lo<z)lo=z;
 if(zmax && lo>zmax)return;
 if(d*lo*lo>=2n*S*lo+S+6n)return;
 if(M*lo*(S*(lo+1n)+6n)<=minHeight*(d*lo-S))return;
 total++;
 const maxOrder=(S+hs(S*S+d*(S+6n+d))-d)/d;
 let hi=zmax&&zmax<maxOrder?zmax:maxOrder;
 if(lo%2n===0n)lo++;
 if(hi%2n===0n)hi--;
 if(lo>hi)return;
 const j=(u)=>((u+1n)*(2n*M*u+6n))/(d*u-S);
 const productCeilingAt=u=>{const n=u*(S*(u+1n)+6n);const a=d*u-S;return (n+a-1n)/a;};
 const rhi=lo*(S*(lo+1n)+6n)/(d*lo-S);
 if(productCeilingAt(hi)>rhi)return;
 const jHi=j(lo); let ghi=jHi;
 const broad=(hi+1n)*(M*hi/6n+1n);
 if(broad<ghi)ghi=broad;
 if(extra!==null&&extra<ghi)ghi=extra;
 const kMax=(C*ghi-3n)/x;
 if(kMax<kHeight)return;
 const kFromR=(m*productCeilingAt(hi)-39n+w-1n)/w;
 const kFineLow=kFromR>kHeight?kFromR:kHeight;
 const kFromMaxR=(m*rhi-39n)/w;
 const kFineUp=kFromMaxR<kMax?kFromMaxR:kMax;
 function span(prog,a,b){
  if(!prog||a>b)return [0n,0n];
  const [rem,step]=prog;
  const first=a+mod(rem-a,step);
  return first>b?[first,0n]:[first,(b-first)/step+1n];
 }
 const [oldStart,old]=span(CRTold,kHeight,kMax);
 const [start,fine]=span(CRT,kFineLow,kFineUp);
 if(old>0n)oldNonempty++;
 if(fine>0n)fineNonempty++;
 if(old>4096n)oldWide++;
 if(fine>4096n)newWide++;
 if(old>0n||fine>0n)records.push({p,q,r,kind,m:String(m),C:String(C),M:String(M),S:String(S),d:String(d),lo:String(lo),hi:String(hi),old:String(old),fine:String(fine),start:String(start),step:String(CRT?.[1]??0n)});
}
function compose(m,C){
 const j=x===1n?mod(-3n,C):mod(-3n*inv(x,C),C);
 const a=w*C,g=gcd(a,m),rhs=-39n-w*j;
 if(rhs%g)return null;
 const len=m/g;
 return [j+C*mod(rhs/g*inv(a/g,len),len),C*len];
}
for(let i=0;primes[i]<=211;i++){
 const p=primes[i],pB=BigInt(p),hi2=cap(pB,pB+1n,4);
 if(hi2>=primes.at(-1))throw Error("Second-prime sieve bound");
 for(let j=i+1;primes[j]<=hi2;j++){
  const q=primes[j],qB=BigInt(q),P2=pB*qB,Q2=(pB+1n)*(qB+1n),hi3=cap(P2,Q2,3);
  if(hi3>=primes.at(-1))throw Error("Third-prime sieve bound");
  for(let k=j+1;primes[k]<=hi3;k++){
   const r=primes[k],rB=BigInt(r),z=BigInt(primes[k+1]),P=P2*rB,Q=Q2*(rB+1n);
   const B=104n*Q,C=8n*Q,m=105n*P,A=m-B,M=m*x,S=(208n*x-16n)*Q,d=2n*M-S;
   if(d<=0n || (B*(2n*z+1n)-A*z*z)*x<=C*(z+1n)*(z+1n)-3n || gcd(2n*M,S)!==6n)continue;
   const c1=compose(m,C),c4=compose(m,4n*C);
   valid++;
   if(A<0n){
     if(x*(-A)<C)checkBranch(p,q,r,"above",m,C,M,S,d,z,0n,null,c1,c4);
     continue;
   }
   if(A===0n)throw Error("impossible A");
   const uc=(B-1n)/A;
   if(uc>=z && x*(B-A*uc)<C*(uc+1n)&& M*uc>=need)checkBranch(p,q,r,"cross",m,C,M,S,d,z,uc,null,c1,c4);
   const tail=B/A+1n, u0=z>tail?z:tail,u1=2n*B/A+1n;
   if(u0<=u1){
    const ff=u=>(B*u*(u+1n)-1n)/(A*u-B),gg=u=>(m*u*(u+1n)-1n)/(A*u-B);
    const F0=ff(u0),F1=ff(u1),G0=gg(u0),G1=gg(u1);
    const F=F0>F1?F0:F1,G=G0>G1?G0:G1;
    if(M*F>minHeight&&x<=C*G-3n)checkBranch(p,q,r,"below",m,C,M,S,d,u0,u1,G,c1,c4);
   }
  }
 }
}
records.sort((a,b)=>BigInt(a.fine)>BigInt(b.fine)?-1:BigInt(a.fine)<BigInt(b.fine)?1:0);

const sievePrimes=[3,5,7,11,13,17,19,23,29,31,37,41,43,47,53,59,61,67,71,73,79,83,89,97];
const pairs64=new Uint8Array(4096);
for(let p=1;p<64;p+=2)for(let q=1;q<64;q+=2)pairs64[((p+q)%64)*64+p*q%64]=1;
const squares=new Map(sievePrimes.map(m=>{
 const a=new Uint8Array(m);for(let r=0;r<m;r++)a[r*r%m]=1;return [m,a];
}));
const bx=169n**4n,bw=13n*bx-1n, floorHeight=3n*10n**32n;
function crit(row,combinedLimit=50_000_000,maxOffsets=200_000){
 const count=Number(row.fine);
 if(count===0)return {exact:0,visited:0,candidates:[],period:1,offsets:0};
 if(!Number.isSafeInteger(count))throw Error("Too many slots for Number indices");
 const start=BigInt(row.start),step=BigInt(row.step),m=BigInt(row.m),C=BigInt(row.C),M=BigInt(row.M),S=BigInt(row.S);
 if((bw*start+39n)%m||bw*step%m||(bx*start+3n)%C||bx*step%C)throw Error("Invalid progression");
 const firstR=(bw*start+39n)/m,deltaR=bw*step/m, firstL=(bx*start+3n)/C-firstR-1n,deltaL=bx*step/C-deltaR;
 const masks=[];
 for(const mod of [64,...sievePrimes]){
  if(BigInt(mod)>=BigInt(row.lo))continue;
  const B=BigInt(mod),r=Number((firstR%B+B)%B),dr=Number((deltaR%B+B)%B),l=Number((firstL%B+B)%B),dl=Number((deltaL%B+B)%B);
  const mask=new Uint8Array(mod);
  let hits=0;
  for(let i=0;i<mod;i++){
   const u=(r+i*dr)%mod,v=(l+i*dl)%mod;
   const yes=mod===64?pairs64[v*64+u]:Boolean(u&&squares.get(mod)[(v*v-4*u+4*mod)%mod]);
   if(yes){mask[i]=1;hits++;}
  }
  if(hits===0)return {exact:0,visited:0,candidates:[],period:1,offsets:0};
  if(hits<mod)masks.push({mod,mask,hits});
 }
 let period=1,offsets=[0];
 const comps=[], rest=[];
 for(const a of masks.sort((a,b)=>a.hits/a.mod-b.hits/b.mod)){
  if(count>20000 && period*a.mod<=combinedLimit && offsets.length*a.hits<=maxOffsets){
   const next=[];
   for(const offset of offsets)for(let j=0;j<a.mod;j++){
    const index=offset+j*period;
    if(a.mask[index%a.mod])next.push(index);
   }
   offsets=next;
   period*=a.mod;
   comps.push(a.mod);
  }else rest.push(a);
 }
 const candidates=[];let exact=0,visited=0;
 for(const offset of offsets)outer:for(let i=offset;i<count;i+=period){
  visited++;
  for(const {mod,mask} of rest)if(!mask[i%mod])continue outer;
  const R=firstR+BigInt(i)*deltaR,L=firstL+BigInt(i)*deltaL,D=L*L-4n*R;
  if(D<0n)continue;
  exact++;
  const r=hs(D);
  if(r*r!==D||(L-r)%2n)continue;
  const u=(L-r)/2n,v=(L+r)/2n;
  if(u>=BigInt(row.lo)&&u<=BigInt(row.hi)&&u%2n&&v>=u+2n&&v%2n&&M*u*v>floorHeight&&2n*M*u*v-S*(u+1n)*(v+1n)===6n)candidates.push([String(u),String(v)]);
 }
 return {exact,visited,candidates,period,offsets:offsets.length,comps};
}


function replay(combinedLimit,maxOffsets) {
  let states=0, slots=0n, visited=0n, exact=0;
  const candidates=[], rootStates=[];
  for(const row of records){
    if(row.fine==="0")continue;
    const result=crit(row,combinedLimit,maxOffsets);
    states++;
    slots+=BigInt(row.fine);
    visited+=BigInt(result.visited);
    exact+=result.exact;
    if(result.exact)rootStates.push([row.p,row.q,row.r,row.kind,result.exact]);
    if(result.candidates.length)candidates.push([row.p,row.q,row.r,row.kind,result.candidates]);
  }
  return {states,slots:String(slots),visited:String(visited),exact,candidates,rootStates};
}

if(total!==921557)throw Error("R318 branch-state count mismatch");
const firstReplay=replay(50_000_000,200_000);
console.log(JSON.stringify({r318States:total,...firstReplay},null,2));
if(firstReplay.states!==6017 || firstReplay.slots!=="23571803581" || firstReplay.exact!==111 || firstReplay.candidates.length)
  throw Error("b=4 replay result mismatch");
if(process.argv.includes("--audit")){
  const audit=replay(29_000_000,155_000);
  console.log(JSON.stringify(audit,null,2));
  if(audit.states!==firstReplay.states || audit.slots!==firstReplay.slots || audit.exact!==firstReplay.exact ||
    JSON.stringify(audit.rootStates)!==JSON.stringify(firstReplay.rootStates) || audit.candidates.length)
    throw Error("Different residue partitions returned different results");
}

