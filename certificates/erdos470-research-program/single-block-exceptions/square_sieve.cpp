// Test every odd square y <= 5e13 via prime-power divisor sums for y=t^2.
#include <cstdint>
#include <iostream>
#include <vector>
using I = std::uint64_t;
int main() {
    constexpr int n=7071067; // floor(sqrt(5e13))
    static_assert(I(n)*n<=50000000000000ULL && I(n+1)*(n+1)>50000000000000ULL);
    std::vector<int> least(n+1);
    for(int p=3;p<=n;p+=2) if(!least[p]) {
        least[p]=p;
        if(p<=n/p) for(I j=I(p)*p;j<=n;j+=2*p) if(!least[j]) least[j]=p;
    }
    I roots=0,ratios=0;
    for(int t=3;t<=n;t+=2) {
        int rem=t;
        I sig=1,y=I(t)*t;
        while(rem>1){
            int p=least[rem];I power=1,sum=1;
            do { rem/=p; power*=p; sum+=power; power*=p; sum+=power; } while(rem%p==0);
            sig*=sum;
        }
        ++roots;
        if(sig>=2*y) continue;
        I g=2*y-sig;
        if(y%g!=0) continue;
        ++ratios;
        std::cout<<"t "<<t<<" g "<<g<<" p "<<2*(y/g)+1<<"\n";
    }
    std::cout<<"roots "<<roots<<" ratios "<<ratios<<"\n";
}
