// Exact support and height test for the four rigid actual excesses at P=815634435.
const P=815634435n, PN=Number(P), S=2n*P-6n;
const count={triples:[0,0,0,0],boxes:0,notDeficient:0,crossing:0,huge:0,weakD:0,terminalIntegers:0,primeBoxes:0,heightNodes:0,hits:0,maxWindow:0}, holes=[],hits=[];
const check=(v,m)=>{if(!v)throw Error(m||'assertion');};
const pow=(p,k)=>p**BigInt(k);
function rootBound(p,k){const x=pow(p,k);return [(p*x-1n)/(p-1n),x];}
function bounds(bases,mins,free,upper){
  let u=S,v=P;
  for(let j=0;j<bases.length;j++){const p=bases[j];const [a,b]=upper&&free[j]?[p,p-1n]:rootBound(p,mins[j]); u*=a;v*=b;}
  return [u,v];
}
const basesMR=[2n,325n,9375n,28178n,450775n,9780504n,1795265022n];
function prime(n){
  if(n<2n)return false;for(const p of [2n,3n,5n,7n,11n,13n,17n,19n,23n,29n,31n,37n]){if(n%p===0n)return n===p;}
  if(n>=(1n<<64n))throw Error("MR range");
  let d=n-1n,k=0;while(d%2n===0n){d/=2n;k++;}
  step:for(let a of basesMR){a%=n;if(!a)continue;let b=d,z=1n;while(b){if(b%2n)z=z*a%n;a=a*a%n;b/=2n;}
    if(z===1n||z===n-1n)continue;
    for(let j=1;j<k;j++){z=z*z%n;if(z===n-1n)continue step;}return false;}
  return true;
}
function height(b,m,f,E){
  count.heightNodes++;
  const [a,n]=bounds(b,m,f,false);
  const e=a-2n*n-E;
  if(e>0n)return;
  if(!f.some(Boolean)){if(e===0n){count.hits++;hits.push([b,m,E]);}return;}
  const [u,v]=bounds(b,m,f,true);const g=u-2n*v;
  if(g<=0n)return;
  const J=f.reduce((z,k,i)=>k?[...z,i]:z,[]);
  const limits=J.map(j=>{
    let k=m[j];const p=b[j],z=pow(p,m[j]);
    while(2n*BigInt(J.length)*u>=g*pow(p,k+1)||2n*E*v*z>=g*n*pow(p,k))k++;
    return k;
  });
  let baseM=m.slice();
  for(let j=0;j<J.length;j++){
    const idx=J[j],ff=f.slice();ff[idx]=false;
    for(let k=baseM[idx];k<limits[j];k++){
      const mm=baseM.slice();mm[idx]=k;height(b,mm,ff,E);
    }
    baseM[idx]=limits[j];
  }
}
function visit(r,alpha,beta,delta,i){
  count.triples[i]++;
  const q=r+BigInt(alpha),s=r+BigInt(beta),E=P+r+BigInt(delta);
  if(r+q<=E)return;
  const b=[r,q,s], cache=new Map();
  for(let i1=1;i1<=3;i1++)for(let i2=1;i2<=3;i2++)for(let i3=1;i3<=3;i3++){
    count.boxes++;
    let m=[i1,i2,i3],f=m.map(x=>x===3);
    const [lo,H0]=bounds(b,m,f,false),[hi,den]=bounds(b,m,f,true);
    let D0=2n*H0-lo,Dhi=2n*den-hi;
    if(D0<=0n){count.notDeficient++;continue;}
    if(Dhi<=0n){count.crossing++;holes.push(["cross",r,alpha,beta,m]);continue;}
    if(Dhi*H0<=E*den){count.weakD++;holes.push(["weak",r,alpha,beta,m]);continue;}
    check(Dhi*H0>E*den*P,"E/D < 1/P");
    // e=1: t=Z-E/D with 0<E/D<1/P. e>=2: Z<t<Z+1.
    const zLo=(lo*P-D0)/(D0*P)+1n, zHi=(hi+Dhi-1n)/Dhi;
    let L=zLo;if(L<=E)L=E+1n;if(L<=s)L=s+1n;if(L%2n===0n)L++;
    if(zHi-L>10000n){count.huge++;holes.push(["large",r,alpha,beta,m,zHi-L]);continue;}
    if(zHi>=L)count.maxWindow=Math.max(count.maxWindow,Number(zHi-L+1n));
    check(zHi-L<2n,"at most one odd terminal integer per box");
    for(let t=L;t<=zHi;t+=2n){
      count.terminalIntegers++;
      let possible=cache.get(t);
      if(possible===undefined){possible=prime(t);cache.set(t,possible);}
      if(!possible)continue;
      count.primeBoxes++;
      height([...b,t],[...m,1],[...f,true],E);
    }
  }
}
const low=PN-10, high=Math.floor(PN*6/5), span=1<<20, cap=Math.floor(Math.sqrt(high+10))+1;
const fine=new Uint8Array(cap+1), small=[];
for(let p=3;p<=cap;p+=2)if(!fine[p]){small.push(p);if(p*p<=cap)for(let j=p*p;j<=cap;j+=2*p)fine[j]=1;}
const patterns=[[2,6,5,-2],[4,6,1,2],[4,10,1,2],[6,10,1,2]];
for(let L=low;L<=high;L+=2*span){
  const R=Math.min(high,L+2*span-2), marks=new Uint8Array(((R-L)>>1)+7);
  for(const p of small){
    let j=Math.ceil(L/p)*p;if(j%2===0)j+=p;
    for(let pos=(j-L)>>1;pos<marks.length;pos+=p)marks[pos]=1;
  }
  for(let r=L,pos=0;r<=R;r+=2,pos++){
    if(marks[pos])continue;const mod=r%6;if(mod===3)continue;
    for(let i=0;i<4;i++){const [q,s,rr,delta]=patterns[i];
      if(mod===rr&&!marks[pos+(q>>1)]&&!marks[pos+(s>>1)])visit(BigInt(r),q,s,delta,i);
    }
  }
}
emit(count);emit(holes.slice(0,30));emit(hits);
check(!holes.length && !hits.length, "nonempty residual");
check(count.triples.reduce((x,y)=>x+y,0)*27===count.boxes,"coverage count");

const control=[819712627n,827868953n,848259827n,6525075481n], want=[5,1,2,2];
const [cSig,cN]=bounds(control,want,[false,false,false,false],false);
const cE=cSig-2n*cN;
check(cE>0n,"positive actual excess control");
height(control,[3,1,1,1],[true,true,true,true],cE);
check(hits.some(z=>z[1].join(",")===want.join(",")),"positive all-height solver control");
emit({positiveControl:want,controlNodes:count.heightNodes});

function emit(x){console.log(JSON.stringify(x,(key,val)=>typeof val==="bigint"?val.toString():val));}
