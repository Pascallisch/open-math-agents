// Independent direct-cell L=720 replay for the five-free signed deficits.
// Embedded mask data were independently generated from the pinned 1990-mask JSON.
#include <bits/stdc++.h>
using namespace std;
#include "independent-deficit-audit-data.hpp"
constexpr int L=720,C=L*L;
int mpow(int a,int n,int p){long long r=1;while(n){if(n&1)r=r*a%p;a=(long long)a*a%p;n>>=1;}return r;}
bool prime(int p){if(p<2)return false;for(int d=2;d*d<=p;d++)if(p%d==0)return false;return true;}
bool smooth(int n){for(int p:{2,3})while(n%p==0)n/=p;return n==1;}
struct Row{int p,h;bool bad,exact;vector<uint16_t> a,b;array<uint64_t,5> inc;};
int main(){vector<Row> rows;vector<int> bad;for(int p=5;p<=721;p++)if(prime(p)&&L%(p-1)==0&&!smooth(p+1))bad.push_back(p);
 auto add=[&](int p,bool bd,int idx){int h=(p-1)/gcd(p-1,L);Row z{p,h,bd,L%(p-1)==0,vector<uint16_t>(L),vector<uint16_t>(L),{}};for(int k=0;k<L;k++){z.a[k]=mpow(2,h*k,p);z.b[k]=mpow(3,h*k,p);}if(!bd)for(int m=0;m<(int)masks.size();m++)if(masks[m]>>idx&1)z.inc[m/64]|=1ULL<<(m%64);rows.push_back(move(z));};
 for(int p:bad)add(p,true,-1);for(int i=1;i<(int)palette.size();i++)add(palette[i],false,i);
 for(int D=1;D<=1483;D++){if(gcd(D,6)!=1)continue;vector<int> targets;for(auto &z:rows)targets.push_back(mpow((z.p-D%z.p)%z.p,z.h,z.p));array<uint64_t,5> found{};
  for(int i=0;i<L;i++)for(int j=0;j<L;j++){
   bool pass=true;for(int v=0;v<(int)bad.size();v++){auto &z=rows[v];if((int)z.a[i]*z.b[j]%z.p==targets[v]){pass=false;break;}}if(!pass)continue;
   array<uint64_t,5> M={~0ULL,~0ULL,~0ULL,~0ULL,(1ULL<<16)-1};
   for(int v=bad.size();v<(int)rows.size();v++){auto &z=rows[v];bool hit=(int)z.a[i]*z.b[j]%z.p==targets[v];for(int w=0;w<5;w++)M[w]&=hit?(z.exact?z.inc[w]:~0ULL):~z.inc[w];if(!(M[0]|M[1]|M[2]|M[3]|M[4]))break;}
   for(int w=0;w<5;w++)found[w]|=M[w];
  }
  int count=0;for(auto z:found)count+=__builtin_popcountll(z);if(count){cout<<"first normalized deficiency "<<D<<" count "<<count<<" masks";for(int k=0;k<(int)masks.size();k++)if(found[k/64]>>(k%64)&1)cout<<' '<<masks[k];cout<<'\n';return 0;}
 }
}
