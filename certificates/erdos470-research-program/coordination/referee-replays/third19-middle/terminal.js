const LO=Number(process.argv[2]||155057),HI=Number(process.argv[3]||249999);
const m=process.argv[4].split(",").map(Number),es=process.argv[5].split(",").map(BigInt);
const CAP=3000000,cap=BigInt(CAP),E=es.reduce((a,b)=>a>b?a:b);
const sigma=(r,e)=>(r**BigInt(e+1)-1n)/(r-1n);
const C=1n,K=1n;
const ceil=(a,b)=>(a+b-1n)/b;
const f=new Uint8Array(CAP+1).fill(1);f[0]=f[1]=0;
for(let i=2;i*i<=CAP;i++)if(f[i])for(let j=i*i;j<=CAP;j+=i)f[j]=0;
const next=new Int32Array(CAP+2).fill(CAP+1),lin=new Int32Array(CAP+2).fill(CAP+1);
for(let i=CAP;i>=0;i--){next[i]=f[i]?i:next[i+1];lin[i]=f[i]?i:lin[i+1];}
const ws=[3n,5n,7n,11n,13n,17n,19n,23n,29n,31n,37n,41n,43n,47n];
const valid=(q,isLin)=>q>=2n&&(q<=cap?f[Number(q)]!==0:!!(q&1n)&&ws.every(t=>q%t!==0n));
const stats={ps:0,states:0,splits:0,crossing:0,nondef:0,linearFlags:0,repeatFlags:0,leafExact:0,maxCutoffs:[0,0,0,0,0,0],greatestDepth:0,modDrops:0};
const hits=[];
function pow(q,Q){let v=0;while(Q>1n&&Q%q===0n){Q/=q;v++;}return Q===1n?v:0;}
const Bmax=(a,b)=>a>b?a:b;
for(let p=LO;p<=HI;p++){
 if(!f[p])continue;
 stats.ps++;
 const P=[3n,7n,19n,23n,29n,BigInt(p)],mins=m.concat(1),pq=BigInt(p+2);
 const memo=P.map(()=>new Map());
 const get=(i,e)=>{const m=memo[i];if(!m.has(e)){const p=P[i],x=p**BigInt(e);m.set(e,[x,(p*x-1n)/(p-1n),p*x]);}return m.get(e)};
 function scan(e,mask,depth){
  stats.states++;stats.greatestDepth=Math.max(stats.greatestDepth,depth);
  let s=K,d=C,A=K,B=C,t=-1,small;
  for(let i=0;i<P.length;i++){
   const [x,y,z]=get(i,e[i]);s*=y;d*=x;
   if((mask>>i)&1){A*=P[i];B*=P[i]-1n;if(t===-1||z<small){t=i;small=z;}}
   else {A*=y;B*=x;}
  }
  const a=2n*d-s,b=2n*B-A;
  if(a<=0n){stats.nondef++;return;}
  if(b<=0n){stats.crossing++;split();return;}
  if(A*pq<=2n*B*(pq-1n))return;
  if(!mask){
   stats.leafExact++;
   const Es=es;
   for(const E of Es){
    if((s-E)%a===0n){
     const q=(s-E)/a;
     if(q>=pq&&valid(q,true))hits.push([p,e,String(q),1,String(E)]);
    }
    const q=ceil(s,a),R=s-a*(q-1n),z=s+E*(q-1n);
    if(R>0n&&R<a&&q>=pq&&valid(q,false)&&z%R===0n){const u=pow(q,z/R);if(u>=2)hits.push([p,e,String(q),u,String(E)]);}
   }
   return;
  }
  const q0=Bmax(pq,ceil(s-E,a)),q1=A/b;
  if(q0<=q1){
    let pot=false;
    if(q0<=cap&&BigInt(lin[Number(q0)])<=q1&&lin[Number(q0)]<=CAP)pot=true;
    const L=Bmax(cap+1n,q0);
    if(!pot&&L<=q1){
     if(q1-L>32n)pot=true;
     else for(let q=L;q<=q1;q++)if(valid(q,true)){pot=true;break;}
    }
    if(pot){stats.linearFlags++;split();return;}
  }
  const j0=Bmax(pq,ceil(s,a)),j1=ceil(A,b);
  const u=Bmax(j0,cap+1n);
  if(u<=j1&&j1-u>32n){stats.repeatFlags++;split();return;}
  for(let q=j0;q<=j1;q=q<cap?BigInt(next[Number(q)+1]):q+1n){
   if(!valid(q,false))continue;
   const U=A-b*(q-1n),V=s-a*(q-1n);
   if(U<=0n)continue;
   const minQ=ceil(A,U);
   if(V<=0n){stats.repeatFlags++;split();return;}
   const maxQ=(s+E*(q-1n))/V;
   let Q=q*q;while(Q<minQ)Q*=q;
   if(Q<=maxQ){stats.repeatFlags++;split();return;}
  }
  function split(){
   if(!mask||depth>160)throw Error('unresolved '+[p,e,mask,depth]);
   stats.splits++;stats.maxCutoffs[t]=Math.max(stats.maxCutoffs[t],e[t]);
   scan(e,mask^(1<<t),depth+1);
   const g=e.slice();g[t]++;scan(g,mask,depth+1);
  }
 }
 scan(mins,63,0);
}
console.log(JSON.stringify({LO,HI,sieveCAP:CAP,stats,hits},null,2));
