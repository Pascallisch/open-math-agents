// Separate least-factor sigma sieve on odd integers, followed by exact bitsets.
#include <algorithm>
#include <array>
#include <bitset>
#include <cassert>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <map>
#include <vector>
int main(int argc, char** argv) {
  assert(argc==2);
  constexpr int M=10000000;
  std::array<std::vector<uint64_t>,161> row;
  std::ifstream data(argv[1]);
  assert(data);
  for(int k=1;k<=160;k++) {
    int e,c;
    data >> e >> c;
    assert(e==k && c>=0);
    for(int i=0;i<c;i++) { uint64_t a; data>>a; assert(data); row[e].push_back(a); }
  }
  std::vector<int> spf(M/2), sig(M/2);
  sig[0]=1;
  for(int p=3;p*p<=M;p+=2) if(!spf[p/2])
    for(int n=p*p;n<=M;n+=2*p) if(!spf[n/2]) spf[n/2]=p;
  unsigned abundant=0, scoped=0, weird=0;
  std::map<int,int> excess;
  for(int n=3;n<=M;n+=2) {
    int p=spf[n/2], S=n+1;
    if(p) {
      int t=n, power=1, geom=1;
      do { t/=p; power*=p; geom+=power; } while(t%p==0);
      S=geom*sig[t/2];
    }
    sig[n/2]=S;
    int E=S-2*n;
    if(E<=0) continue;
    abundant++;
    if(E>160) continue;
    scoped++;
    excess[E]++;
    assert(E<n);
    bool table=std::any_of(row[E].begin(),row[E].end(),[&](uint64_t d){return uint64_t(n)%d==0;});
    std::bitset<161> sums(1);
    for(int d=1;d<=E;d+=2) if(n%d==0) sums|=sums<<d;
    assert(table==sums[E]);
    if(!table) weird++;
  }
  assert(abundant==20661 && scoped==32 && !weird);
  std::cout<<abundant<<" odd abundant; "<<scoped<<" with E<=160; zero mismatches, zero odd weird in audited slice\n";
  for(auto [e,n]:excess) std::cout<<e<<":"<<n<<" ";
  std::cout<<"\n";
}
