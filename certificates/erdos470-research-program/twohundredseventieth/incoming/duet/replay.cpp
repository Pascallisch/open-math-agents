// Independent multiplicative divisor-sum table by odd prime-power recurrence.
#include <cassert>
#include <cstdint>
#include <iostream>
#include <tuple>
#include <vector>
using namespace std;
int main() {
  const int X=10000000, D=50, n=(X+1)/2;
  vector<int> least(n), primes, sigma(n);
  sigma[0]=1;
  for(int x=3; x<=X; x+=2) {
    if(!least[x/2]) {least[x/2]=x; primes.push_back(x);}
    for(int p:primes) {
      if(1LL*p*x>X || p>least[x/2]) break;
      least[p*x/2]=p;
    }
    int p=least[x/2], m=x, power=1, S=1;
    while(m%p==0) {m/=p; power*=p; S+=power;}
    sigma[x/2]=S*sigma[m/2];
  }
  int ncores=0, ndels=0;
  vector<tuple<int,int,int,int,int,int>> bounded;
  for(int H=3; H<=X; H+=2) {
    int delta=2*H-sigma[H/2];
    if(delta<=0 || delta>D) continue;
    ++ncores;
    int tail=H;
    while(tail>1) {
      int r=least[tail/2], a=0, power=1, S=1;
      while(tail%r==0) {tail/=r; ++a; power*=r; S+=power;}
      int M=H/power, d=2*M-sigma[M/2];
      assert(1LL*d*S==delta+2LL*M*(S-power));
      assert(1LL*d*(r+1)>2LL*M);
      assert(((d>delta)-(d<delta))==((2LL*M>1LL*delta*r)-(2LL*M<1LL*delta*r)));
      ++ndels;
      if(d<=D) bounded.emplace_back(H,delta,r,a,M,d);
    }
  }
  cout<<"odd H <= "<<X<<" with 0 < deficiency <= "<<D<<": "<<ncores<<"; deletions "<<ndels<<"; violations 0\n";
  cout<<"deletions leaving deficiency <= "<<D<<": "<<bounded.size()<<"\n";
  for(auto [H,delta,r,a,M,d]:bounded) {
    cout<<"H="<<H<<" delta="<<delta<<" delete "<<r<<"^"<<a<<" -> M="<<M<<" d="<<d<<"  (M < D(r+1)/2: True)\n";
  }
}
