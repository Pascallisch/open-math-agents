// Profile the saturated-below-two branch only. No roots searched here.
#include <algorithm>
#include <array>
#include <cstdint>
#include <cmath>
#include <iostream>
#include <vector>
using U=uint64_t;
using W=__uint128_t;
W pw(W x,int a){W m=1;while(a--)m*=x;return m;}
U bound(U P,U Q,int rem){
    if(104*Q>=105*P)return 0;
    auto ok=[&](U p){return W(104)*Q*pw(p+1,rem)>W(105)*P*pw(p,rem);};
    U l=1,h=2;while(ok(h))h*=2;
    while(h-l>1){U x=(l+h)/2;if(ok(x))l=x;else h=x;}
    return l;
}
int main(int argc,char**argv){
    bool seed=argc>1;
    U cap=4'000'000;
    std::vector<bool> cmp(cap/2+1);
    for(U n=3;n*n<=cap;n+=2)if(!cmp[n/2])for(U m=n*n;m<=cap;m+=2*n)cmp[m/2]=true;
    std::vector<U> primes;
    for(U n=101;n<=cap;n+=2)if(!cmp[n/2]&&n%13!=12&&(!seed||(n%5!=4&&n%7!=6)))primes.push_back(n);
    U m2=0,m3=0,m4=0,sum=0;
    std::array<U,4> c={},bad={},hist={};std::array<U,3> xmax={};
    for(U p:primes){
      if(p>211)break;++c[1];U k=bound(p,p+1,4);if(!k){++bad[1];continue;} m2=std::max(m2,k);
      for(auto q=std::upper_bound(primes.begin(),primes.end(),p);q!=primes.end()&&*q<=k;++q){
        ++c[2];U b=bound(p*(*q),(p+1)*(*q+1),3);if(!b){++bad[2];continue;} m3=std::max(m3,b);
        if(b>cap)return 2;
        for(auto r=q+1;r!=primes.end()&&*r<=b;++r){
          ++c[3];U B=104*(p+1)*(*q+1)*(*r+1),D=105*p*(*q)*(*r);
          if(B>D){++bad[3];continue;} if(B==D)return 3;
          D-=B;
          U a=2*B/D+1;while(W(B)*(2*a+1)<=W(D)*a*a)--a;
          if(a>m4){m4=a;xmax={p,*q,*r};}
          if(a>*r){
            sum+=a-*r;++hist[a>=100'000'000?3:a>=10'000'000?2:a>=1'000'000?1:0];
          }
        }
      }
    }
    std::cout<<"prefix 1-3 ";
    for(int j=1;j<=3;++j)std::cout<<c[j]<<"/"<<bad[j]<<" ";
    std::cout<<"\nmax next caps "<<m2<<" "<<m3<<" "<<m4;
    std::cout<<"; max attained at "<<xmax[0]<<" "<<xmax[1]<<" "<<xmax[2];
    std::cout<<"\ncandidate integer spans sum "<<sum<<"; hist ";
    for(U a:hist)std::cout<<a<<" ";
    std::cout<<"\n";
}
