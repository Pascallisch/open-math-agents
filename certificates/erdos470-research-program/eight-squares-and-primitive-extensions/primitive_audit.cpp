#include <cstdint>
#include <iostream>
#include <vector>
#include <algorithm>
using U=std::uint64_t;
int main() {
    constexpr unsigned cap=3673845;
    // Compute sigma by adding odd divisors to their odd multiples.
    std::vector<unsigned> sigma(cap/2+1,1);
    for(unsigned d=3;d<=cap;d+=2)
        for(unsigned n=d;n<=cap;n+=2*d)sigma[n/2]+=d;
    std::vector<bool> nonprimitive(cap/2+1,false);
    unsigned primitive=0,endpoints=0,strict_fail=0;
    for(unsigned n=3;n<=cap;n+=2){
        if(sigma[n/2]<2*n || nonprimitive[n/2])continue;
        // Every proper odd multiple inherits this nondeficient divisor.
        for(unsigned m=3*n;m<=cap;m+=2*n)nonprimitive[m/2]=true;
        if(sigma[n/2]==2*n)continue;
        ++primitive;
        unsigned rest=n,P=1;
        for(unsigned p=3;p*p<=rest;p+=2)if(rest%p==0){
            P=p;while(rest%p==0)rest/=p;
        }
        P=std::max(P,rest);
        std::vector<unsigned> small;
        for(unsigned i=1;i*i<=n;i+=2)if(n%i==0){
            if(i<=P)small.push_back(i);
            if(n/i<=P && i*i!=n)small.push_back(n/i);
        }
        std::sort(small.begin(),small.end());
        U subtotal=0;
        for(unsigned k:small){
            subtotal+=n/k;
            auto numerator=std::int64_t(subtotal+n/k)-2*std::int64_t(n);
            if(k==P && numerator>=0){
                ++endpoints;
                std::cout<<"endpoint "<<n<<" "<<k<<" "<<numerator<<"\n";
            }
            if(k<P && numerator>0)++strict_fail;
        }
    }
    std::cout<<"odd primitive abundant inputs "<<primitive<<" nonnegative endpoints "
             <<endpoints<<" strict violations below largest prime "<<strict_fail<<"\n";
    return !(primitive==638 && endpoints==1 && strict_fail==0);
}
