#include <algorithm>
#include <array>
#include <cstdint>
#include <iostream>
#include <vector>
using namespace std;
using U=uint64_t;
U powmod(U a,U b,U m){U z=1;for(;b;b>>=1,a=a*a%m)if(b&1)z=z*a%m;return z;}
int main(){
 const array<U,3> cores={315,1155,815634435};
 const array<int,4> shifts={-2,2,4,8};
 const int B=32000;vector<bool> small(B+1,true);small[0]=small[1]=false;
 for(int p=2;p*p<=B;p++)if(small[p])for(int j=p*p;j<=B;j+=p)small[j]=false;
 for(U A:cores){
  auto ok=[&](U i){U k=12*i;return 3*k*k+5*A*k<A*A;};
  U lo=0,hi=A/12+1;while(hi-lo>1){U m=(lo+hi)/2;if(ok(m))lo=m;else hi=m;}
  if(lo<15){cerr<<A<<" imax="<<lo<<" positions=0 menus=0\n";continue;}
  U maxN=A+12*lo+8; if(maxN>=U(B)*B){cerr<<"sieve bound exceeded\n";return 2;}
  vector<uint8_t> composite(lo+1,0);
  for(U p=5;p<=B && p*p<=maxN;p++)if(small[p]){
   U inv=powmod(12%p,p-2,p);
   for(int j=0;j<4;j++){
    U base=A+shifts[j], residue=((p-base%p)%p)*inv%p;
    U low=15;if(p*p>base)low=max(low,(p*p-base+11)/12);
    U i=residue;if(i<low)i+=((low-i+p-1)/p)*p;
    for(;i<=lo;i+=p)composite[i]|=uint8_t(1u<<j);
   }
  }
  U count=0, positions=0;
  for(U i=15;i<=lo;i++){
   uint8_t mask=composite[i]; if(__builtin_popcount((unsigned)mask)>1)continue;
   ++positions;U n=A+12*i;
   for(int j=0;j<4;j++)for(int k=j+1;k<4;k++)for(int l=k+1;l<4;l++){
    if(mask&((1<<j)|(1<<k)|(1<<l)))continue;
    cout<<A<<' '<<12*i<<' '<<n+shifts[j]<<' '<<n+shifts[k]<<' '<<n+shifts[l]<<'\n';++count;
   }
  }
  cerr<<A<<" imax="<<lo<<" kmax="<<12*lo<<" positions="<<positions<<" menus="<<count<<'\n';
 }
}
