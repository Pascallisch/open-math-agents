// Independent smaller-base traversal in both orientations of the exact excess-six mixed pair.
#include <algorithm>
#include <cassert>
#include <cmath>
#include <cstdint>
#include <cstdlib>
#include <iostream>
#include <set>
#include <tuple>
#include <vector>
using U=uint64_t;
using W=__uint128_t;

U mpow(U a,U b,U n) { U r=1; for(;b;b>>=1,a=W(a)*a%n) if(b&1) r=W(r)*a%n; return r; }
bool prime(U n) {
  if(n<2) return false;
  for(U p:{2,3,5,7,11,13,17,19,23,29,31,37}) if(n%p==0) return n==p;
  U d=n-1; int s=0; while(d%2==0) d/=2,++s;
  for(U a:{2,325,9375,28178,450775,9780504,1795265022}) {
    if(a%n==0) continue;
    U x=mpow(a%n,d,n); if(x==1 || x==n-1) continue;
    bool yes=false; for(int k=1;k<s;k++) { x=W(x)*x%n; if(x==n-1) {yes=true;break;} }
    if(!yes) return false;
  }
  return true;
}
U root(W x) {
  U a=std::sqrt((long double)x);
  while(W(a)*a>x) --a;
  while(W(a+1)*(a+1)<=x) ++a;
  return a;
}
int main(int argc,char**argv) {
  const U cutoff=argc>1 ? std::strtoull(argv[1],nullptr,10) : 50000000;
  assert(cutoff>=3 && cutoff<=50000000);
  std::vector<U> sigma(cutoff/2+1);
  for(U d=1;d<=cutoff;d+=2) for(U h=d;h<=cutoff;h+=2*d) sigma[h/2]+=d;
  U maxr=3,eligible=0;
  for(U H=1;H<=cutoff;H+=2) {
    U s=sigma[H/2];
    if(s>=2*H) continue;
    ++eligible;
    U d=2*H-s;
    maxr=std::max(maxr,(2*s+2*d-1)/d);
  }
  std::vector<bool> composite(maxr+1);
  std::vector<U> primes;
  for(U r=3;r<=maxr;r+=2) if(!composite[r]) {
    primes.push_back(r);
    if(r*r<=maxr) for(U t=r*r;t<=maxr;t+=2*r) composite[t]=true;
  }
  U positions=0;
  std::set<std::tuple<U,U,U>> hits;
  auto record=[&](U H,U s,U p,U q) {
    if(p==q || H%p==0 || H%q==0) return;
    assert(hits.emplace(H,p,q).second);
    std::cout<<"H "<<H<<" singleton "<<p<<" square "<<q<<" sigma "<<s<<"\n";
  };
  for(U H=3;H<=cutoff;H+=2) {
    U s=sigma[H/2];
    if(s>=2*H) continue;
    U d=2*H-s, lo=s/d+1, hi=(2*s+2*d-1)/d;
    for(auto i=std::lower_bound(primes.begin(),primes.end(),lo);i!=primes.end() && *i<=hi;++i) {
      U r=*i; if(H%r==0) continue; ++positions;
      // r is the smaller singleton. The other base is the positive quadratic root.
      U A=r*d-s, B=(r+1)*s, C=B-6;
      assert(A>0 && C>0);
      W disc=W(B)*B+4*W(A)*C;
      U f=root(disc);
      if(W(f)*f==disc && (B+f)%(2*A)==0) {
        U q=(B+f)/(2*A);
        if(q>r && prime(q)) record(H,s,r,q);
      }
      // r is the smaller square base. The other base is determined linearly.
      W X=W(d)*r*r, Y=W(s)*(r+1);
      if(X>Y) {
        W den=X-Y, num=W(s)*(W(r)*r+r+1)-6;
        if(num%den==0) {
          assert(num/den<=UINT64_MAX); // Guard coverage rather than silently skip a large root.
          U p=num/den;
          if(p>r && prime(p)) record(H,s,p,r);
        }
      }
    }
  }
  std::cout<<"SUMMARY "<<cutoff<<" deficient "<<eligible<<" small-base positions "<<positions
           <<" both-orientation triples "<<hits.size()<<" max-sieved-base "<<maxr<<"\n";
}
