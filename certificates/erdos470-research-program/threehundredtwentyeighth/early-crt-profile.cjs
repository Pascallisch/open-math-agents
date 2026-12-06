// Director's b=1 early saturation profile. Does not search final prime pairs.
const fs=require('fs');
const H=BigInt(process.argv[2]||'300000000000000000000000000000000');
const path='early-pole-'+H+'.json';
const frontier=JSON.parse(fs.readFileSync(path));
function inv(a,m){
 let u=0n,v=1n,b=m;
 a=(a%m+m)%m;
 while(a){const k=b/a;[u,v]=[v,u-k*v];[b,a]=[a,b%a];}
 if(b!==1n)throw Error('Not invertible');
 return (u%m+m)%m;
}
function mod(a,m){return (a%m+m)%m;}
function gcd(a,b){while(b)[a,b]=[b,a%b];return a;}
function sqr(n){if(n<2n)return n;let x=1n<<BigInt((n.toString(2).length+1)>>1);while(true){const y=(x+n/x)>>1n;if(y>=x)return x;x=y;}}
const max=Math.max(...frontier.flatMap(row=>row[7].map(interval=>interval[1])));
const cap=max+2000;
if(!Number.isSafeInteger(cap) || cap>=1e9)throw Error('Unsafe third-base sieve extent');
const comp=new Uint8Array((cap>>1)+1);
for(let p=3;p*p<=cap;p+=2)if(!comp[p>>1])for(let j=p*p;j<=cap;j+=p*2)comp[j>>1]=1;
const P=[];
for(let p=101;p<=cap;p+=2)if(!comp[p>>1]&&p%5!==4&&p%7!==6&&p%13!==12)P.push(p);
if(P.at(-1)<=max)throw Error('Missing known next eligible prime');
function lower(x){let a=0,b=P.length;while(a<b){const m=(a+b)>>1;if(P[m]<x)a=m+1;else b=m;}return a;}
const x=169n,w=13n*x-1n;
const kHeight=(H/x-39n)/w+1n;
let rows=0;
const D={first:{r:0,gcd:0,order:0,height:0,crt:0,slots:0n,wide:0},second:{r:0,gcd:0,order:0,height:0,crt:0,slots:0n,wide:0}};
const out=fs.openSync(process.argv[3]||'early-crt-states.ndjson','wx');
let pending=[];
for(const [lane,p,q,F,J,low,high,ranges] of frontier){
 const count=D[lane],P0=BigInt(F),S0=BigInt(J);
 if(!Number.isSafeInteger(F)||!Number.isSafeInteger(J))throw Error('Input not exact');
 if(P0!==105n*x*BigInt(p)*BigInt(q)||S0!==(208n*x-16n)*BigInt(p+1)*BigInt(q+1))throw Error('Prefix mismatch');
 for(const [a,b] of ranges) {
  if(a<low||b>high||a<=q||a>b)throw Error('Bad range');
  for(let j=lower(a);P[j]<=b;j++){
   const r=P[j];
   count.r++;
   const M=P0*BigInt(r),S=S0*BigInt(r+1),d=2n*M-S;
   if(d<=0n||gcd(2n*M,S)!==6n)continue;
   count.gcd++;
   const next=BigInt(P[j+1]);
   const t=S/d+1n;
   let lo=next>t?next:t;
   if(d*lo*lo>=2n*S*lo+S+6n)continue;
   count.order++;
   if(M*lo*(S*(lo+1n)+6n)<=H*(d*lo-S))continue;
   count.height++;
   let hi=(S+sqr(S*S+d*(S+6n+d))-d)/d;
   if(!(lo%2n))lo++;
   if(!(hi%2n))hi--;
   if(lo>hi)continue;
   const den=u=>d*u-S, pr=u=>u*(S*(u+1n)+6n);
   const Rlo=(pr(hi)+den(hi)-1n)/den(hi),Rhi=pr(lo)/den(lo);
   if(Rlo>Rhi)continue;
   const m=M/x,C=8n*BigInt(p+1)*BigInt(q+1)*BigInt(r+1),modulus=4n*C;
   if(gcd(x,modulus)!==1n)throw Error('Forbidden prime residue retained');
   const h=mod(-3n*inv(x,modulus),modulus),e=w*modulus,g=gcd(e,m);
   const rhs=-39n-w*h;
   if(rhs%g)continue;
   const len=m/g,period=modulus*len;
   const rep=h+modulus*mod(rhs/g*inv(e/g,len),len);
   const jExact=(lo+1n)*(2n*M*lo+6n)/den(lo);
   const jSeed=(hi+1n)*(M*hi/6n+1n);
   const jmax=jExact<jSeed?jExact:jSeed;
   const ky=(m*Rlo-39n+w-1n)/w, kz=(m*Rhi-39n)/w;
   const kUpper=(C*jmax-3n)/x;
   const kLo=ky>kHeight?ky:kHeight, kHi=kUpper<kz?kUpper:kz;
   const start=kLo+mod(rep-kLo,period);
   if(start>kHi)continue;
   const fine=(kHi-start)/period+1n;
   if((x*start+3n)%modulus||(w*start+39n)%m)throw Error('Bad progression');
   ++count.crt;count.slots+=fine;
   if(fine>10n**10n)++count.wide;
   pending.push(JSON.stringify({lane,p,q,r,lo:String(lo),hi:String(hi),M:String(M),S:String(S),d:String(d),m:String(m),C:String(C),start:String(start),step:String(period),fine:String(fine)}));
   rows++;
   if(pending.length>=1000){fs.writeSync(out,pending.join('\n')+'\n');pending=[];}
  }
 }
}
if(pending.length)fs.writeSync(out,pending.join('\n')+'\n');
fs.closeSync(out);
console.log(JSON.stringify({height:String(H),rows,max,primeTable:P.length,counts:D},(_,v)=>typeof v==='bigint'?v.toString():v));
