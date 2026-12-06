// Independent exact odd core sweep for Duet C43's E=6 singleton pair.
// Ordinary arithmetic candidates and rare divisor windows go to stdout.
#include <algorithm>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <numeric>
#include <vector>

using U=std::uint64_t;
using W=__uint128_t;
void print(W n) {
    if (n>=10) print(n/10);
    std::cout<<char('0'+n%10);
}

int main(int argc,char**argv){
    const U limit=argc>1?std::stoull(argv[1]):100000000ULL;
    if(limit>100000000ULL)return 1;
    constexpr U B=20000000;
    std::vector<bool> cmp(B/2+1);
    for(U p=3;p*p<=B;p+=2)if(!cmp[p/2])
        for(U n=p*p;n<=B;n+=2*p)cmp[n/2]=true;
    std::vector<std::uint32_t> primes;
    for(U p=3;p<=B;p+=2)if(!cmp[p/2])primes.push_back(p);
    std::vector<std::uint16_t> least(limit/2+1);
    for(U p=3;p*p<=limit;p+=2)if(!least[p/2])
        for(U n=p*p;n<=limit;n+=2*p)
             if(!least[n/2])least[n/2]=static_cast<std::uint16_t>(p);
    U ndef=0, reviewed=0, rare=0, algebra=0;
    for(U m=1;m<=limit;m+=2){
        U x=m;U s=1;
        while(x>1){
            const U p=least[x/2]?least[x/2]:x;
            U term=1, pow=1;
            do {x/=p; pow*=p*p; term+=pow+pow/p;} while(x%p==0);
            s*=term;
        }
        const U twice=2*m*m;
        if(s>=twice)continue;
        ++ndef;
        if(m==1)continue; // T < 0 and both actual factors positive.
        const U d=twice-s;
        const W T=W(s)*s+W(d)*(s-6);
        const U lo=s/d+1, hi=(2*s)/d+1; // deliberately broader than strict bound
        if(hi>B){
            ++rare;
            std::cout<<"RARE "<<m<<" "<<s<<" "<<d<<" ";
            print(T);std::cout<<"\n";
            continue;
        }
        if(hi<3 || hi<lo)continue;
        auto j=std::lower_bound(primes.begin(),primes.end(),lo);
        while(j!=primes.end() && *j<=hi){
            const U p=*j++;
            ++reviewed;
            if(m%p==0)continue;
            const U L=d*p-s;
            if(T%L)continue;
            const W plus=T/L+s;
            if(plus%d)continue;
            const W q=plus/d;
            if(q<=p || m%q==0)continue;
            ++algebra;
            std::cout<<"PAIR "<<m<<" "<<p<<" ";print(q);std::cout<<"\n";
        }
    }
    std::cout<<"COUNTS "<<ndef<<" "<<reviewed<<" "<<rare<<" "<<algebra<<"\n";
}
