// All feasible odd cores for excess two with at most two fresh odd prime bases.
#include <algorithm>
#include <cstdint>
#include <iostream>
#include <numeric>
#include <stdexcept>
#include <string>
#include <vector>
using U = std::uint64_t;

bool feasible(U m, U s) {
    if (m == 1 || s >= 2*m || std::gcd(m,s)!=1) return false;
    // 3,5 maximize the Euler factors for any two distinct odd primes.
    if (15*s <= 16*m) return false;
    const unsigned small[] = {3,5,7,11,13,17,19,23,29,31,37,41,43,47};
    U p=0;
    for (U q : small) {
        if (m%q==0 || s%q==0) continue;
        if (p) return s*p*q > 2*m*(p-1)*(q-1);
        p=q;
    }
    throw std::runtime_error("Extend the small-primes table");
}

int main(int argc,char** argv) {
    if (argc!=2) return 2;
    const U high=std::stoull(argv[1]);
    if (high<3 || high>100000000) return 2;
    std::vector<U> primes;
    for (U p=3;p*p<=high;p+=2) {
        bool prime=true;
        for (U q : primes) {
            if(q*q>p) break;
            if (p%q==0) {prime=false;break;}
        }
        if(prime) primes.push_back(p);
    }
    U count=0;
    for(U start=1;start<=high;start+=200000){
        const U stop=std::min(high,start+199999);
        const U size=(stop-start)/2+1;
        std::vector<U> rem(size), sums(size,1);
        for(U i=0;i<size;++i) rem[i]=start+2*i;
        for(U p:primes){
            if(p*p>stop) break;
            U n=((start+p-1)/p)*p;
            if(n%2==0)n+=p;
            for(;n<=stop;n+=2*p){
                const U ix=(n-start)/2;
                U sig=1;
                while(rem[ix]%p==0) { rem[ix]/=p; sig=sig*p+1; }
                sums[ix]*=sig;
            }
        }
        for(U i=0;i<size;++i){
            if(rem[i]>1)sums[i]*=rem[i]+1;
            const U m=start+2*i;
            if(feasible(m,sums[i])) {std::cout<<m<<' '<<sums[i]<<'\n';++count;}
        }
    }
    std::cerr<<"odd core bound "<<high<<" surviving cores "<<count<<'\n';
}
