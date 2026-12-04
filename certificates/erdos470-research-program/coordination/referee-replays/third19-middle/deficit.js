const lo=Number(process.argv[2]||155057),hi=Number(process.argv[3]||195552);
const sigma=(p,e)=>(p**BigInt(e+1)-1n)/(p-1n);
const C=1n,K=1n, mins=process.argv[4].split(",").map(Number),lim=BigInt(process.argv[5]);
const f=new Uint8Array(hi+1).fill(1);f[0]=f[1]=0;
for(let i=2;i*i<=hi;i++)if(f[i])for(let j=i*i;j<=hi;j+=i)f[j]=0;
const stats={primes:0,boxes:0,split:0,fixed:0,nondef:0,tooDeficient:0,maxDepth:0},hits=[];
for(let p=lo;p<=hi;p++){
 if(!f[p])continue;stats.primes++;
 const P=[3n,7n,19n,23n,29n,BigInt(p)],m=mins.concat(1);
 const cache=P.map(()=>new Map());
 const get=(i,e)=>{const c=cache[i],r=P[i];if(!c.has(e)){const x=r**BigInt(e);c.set(e,[x,(r*x-1n)/(r-1n),r*x]);}return c.get(e);};
 function audit(e,mask,depth){
  stats.boxes++;stats.maxDepth=Math.max(stats.maxDepth,depth);
  let S=K,D=C,A=K,B=C,t=-1,u;
  for(let i=0;i<P.length;i++){
   const [x,y,z]=get(i,e[i]);S*=y;D*=x;
   if((mask>>i)&1){A*=P[i];B*=P[i]-1n;if(t<0||z<u){t=i;u=z;}}
   else {A*=y;B*=x;}
  }
  const gap=2n*D-S;
  if(gap<=0n){stats.nondef++;return;}
  if((2n*B-A)*D>lim*B){stats.tooDeficient++;return;}
  if(!mask){stats.fixed++;if(gap<=lim)hits.push([p,e,String(gap)]);return;}
  if(depth>160)throw Error('sanity bound; still open');
  stats.split++;
  audit(e,mask^(1<<t),depth+1);
  const g=e.slice();g[t]++;audit(g,mask,depth+1);
 }
 audit(m,63,0);
}
console.log(JSON.stringify({lo,hi,stats,hits},null,2));
