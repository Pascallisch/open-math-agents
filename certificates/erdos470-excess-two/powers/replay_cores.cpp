// Independently enumerate eligible cores by adding divisors before testing the actual first two eligible primes.
#include <cstdint>
#include <iostream>
#include <numeric>
#include <string>
#include <vector>
using U=std::uint64_t;
bool prime(U n) {
    for(U d=3;d*d<=n;d+=2) if(n%d==0) return false;
    return true;
}
int main(int argc,char**argv) {
    if(argc!=2) return 2;
    U high=std::stoull(argv[1]);
    if(high<3 || high>100000000) return 2;
    // sigma(n) <= n*(1+log(n)) < 2^32 in this domain.
    std::vector<std::uint32_t> sums(high/2+1,1);
    for(U d=3;d<=high;d+=2)
        for(U t=d;t<=high;t+=2*d) sums[t/2]+=d;
    for(U n=3;n<=high;n+=2) {
        U s=sums[n/2];
        if(s>=2*n || std::gcd(n,s)!=1) continue;
        U numerator=s,denominator=n;
        unsigned found=0;
        for(U q=3;found<2;q+=2) {
            if(prime(q) && n%q && s%q) { numerator*=q; denominator*=q-1;++found; }
        }
        if(numerator>2*denominator) std::cout<<n<<' '<<s<<'\n';
    }
}
