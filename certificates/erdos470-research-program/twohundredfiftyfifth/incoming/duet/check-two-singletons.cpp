// Independent replay by scanning the smaller terminal prime window, not factoring T.
#include <algorithm>
#include <array>
#include <cassert>
#include <cmath>
#include <cstdint>
#include <iostream>
#include <set>
#include <tuple>
#include <vector>
using U = uint64_t;
using W = __uint128_t;
U isqrt(U x) {
  U r=std::sqrt((long double)x);
  while (W(r+1)*(r+1)<=x) ++r;
  while (W(r)*r>x) --r;
  return r;
}
U power(U a,U e,U m) {
  U z=1;
  for(;e;e>>=1,a=W(a)*a%m) if(e&1) z=W(z)*a%m;
  return z;
}
bool prime(U n) {
  if (n<2) return false;
  for(U p:{2,3,5,7,11,13,17,19,23,29,31,37}) if(n%p==0) return n==p;
  U d=n-1; unsigned k=0;
  while(!(d&1)) { d>>=1; ++k; }
  for(U a:{2ULL,325ULL,9375ULL,28178ULL,450775ULL,9780504ULL,1795265022ULL}) {
    if(a%n==0) continue;
    U z=power(a%n,d,n);
    bool ok=z==1||z==n-1;
    for(unsigned i=1;i<k&&!ok;i++) { z=W(z)*z%n; ok=z==n-1; }
    if(!ok) return false;
  }
  return true;
}
int main() {
  constexpr int MAXH=8000000;
  std::vector<uint32_t> sig(MAXH/2);
  for(int d=1;d<MAXH;d+=2) for(int h=d;h<MAXH;h+=2*d) sig[h/2]+=d;
  U cores=0, scanned=0;
  std::vector<std::tuple<U,U,U,U>> hits;
  std::set<U> nums;
  for(U H=1;H<MAXH;H+=2) {
    U S=sig[H/2];
    if(S>=2*H) continue;
    ++cores;
    if(H==1) continue; // any two distinct odd primes have index ≤(4/3)(6/5)<2
    U d=2*H-S;
    int64_t T=int64_t(d)*(int64_t(S)-6)+int64_t(S)*S;
    assert(T>0);
    U lo=std::max<U>(3,S/d+1);
    if(!(lo&1)) ++lo;
    U hi=(S+isqrt(T))/d;
    for(U p=lo;p<=hi;p+=2) {
      ++scanned;
      U A=d*p-S;
      if(U(T)%A) continue;
      U B=U(T)/A;
      if(B<=A || (B+S)%d) continue;
      U q=(B+S)/d;
      if(H%p==0||H%q==0||!prime(p)||!prime(q)) continue;
      U N=H*p*q;
      assert(W(S)*(p+1)*(q+1)==W(2)*N+6);
      hits.push_back({N,H,p,q}); nums.insert(N);
    }
  }
  std::sort(hits.begin(),hits.end());
  assert(cores==3983545&&hits.size()==16&&nums==std::set<U>({8925,32445,442365}));
  for(auto [N,H,p,q]:hits) {
    assert(N%5==0 && N%3==0);
    std::cout<<N<<' '<<H<<' '<<p<<' '<<q<<'\n';
  }
  std::cout<<cores<<" deficient cores, "<<scanned<<" smaller-prime window positions, "<<hits.size()<<" exact completions, "<<nums.size()<<" numbers, all semiperfect\n";
}
