// Enumerate squarefree products by adjoining ascending primes. Replay the local
// test from the exact two-adic square condition and each odd output prime.
#include <array>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <map>
#include <numeric>
#include <set>
#include <utility>
#include <vector>
using U = std::uint64_t;
using Big = __uint128_t;
constexpr int limit=250000;
std::vector<int> primes;
std::map<U,std::vector<U>> cache;
std::set<std::pair<U,U>> accepted;
std::array<int,8> classes{};
int total=0, admitted=0, solutions=0;
const std::vector<U>& output_primes(U n) {
    while(n%2==0) n/=2;
    auto [it,fresh]=cache.try_emplace(n);
    if(fresh) {
        for(U p:primes) {
            if(p*p>n) break;
            if(n%p==0) {
                it->second.push_back(p);
                do {n/=p;} while(n%p==0);
            }
        }
        if(n>1) it->second.push_back(n);
    }
    return it->second;
}
U power_mod(U x,U e,U m) {
    U result=1;
    while(e) {
        if(e%2) result=Big(result)*x%m;
        x=Big(x)*x%m;
        e/=2;
    }
    return result;
}
bool allowed(U u,U v) {
    for(U p:output_primes(v)) {
        if(power_mod(p-1-((u-1)%p),(p-1)/2,p)!=1) return false;
    }
    return true;
}
bool two_ok(U a,U m) {
    U modulus=m & -m, test=std::min<U>(8,modulus);
    return a%test==(modulus/2-1)%test;
}
void check_fresh(U u,U p,U a,U m) {
    if(m==2*a+2) ++solutions;
    if(m>=2*a) return;
    U d=2*a-m;
    U first=std::max<U>(3, (2*a>d+2 ? (2*a-d-2)/d : 0));
    for(U q=first; q<=(2*a-1)/d; ++q) {
        if(!(q%2) || std::gcd(a,q)>1) continue;
        U b=2*a-d*q;
        Big s=q+1;
        while(Big(b)*s<d+2) s=s*q*q+q+1;
        if(Big(b)*s==d+2) {
            bool prime=q>1;
            for(U v=2;v*v<=q;++v) if(q%v==0) {prime=false;break;}
            if(prime) {++solutions;std::cerr<<"candidate "<<u<<" "<<p<<" "<<q<<"\n";}
        }
    }
}
void visit(U u,U m,const std::vector<int>& ps) {
    ++total;
    bool baseline=two_ok(u,m), passed=false;
    std::vector<U> donors;
    if(baseline) donors.push_back(1);
    else for(U p:ps) if(two_ok(u*p*p,m*(p*p+1))) donors.push_back(p);
    if(donors.empty()) return;
    for(U p:ps) if(!allowed(u,p+1)) return;
    for(U p:donors) {
        if(p!=1 && !allowed(u,p*p+1)) continue;
        passed=true;
        accepted.emplace(u,p);
        check_fresh(u,p,u*p*p,p==1?m:m*(p*p+1));
    }
    if(passed) {++admitted;++classes[u%8];}
}
void walk(U u,U m,std::size_t start,std::vector<int>& ps) {
    for(std::size_t i=start;i<primes.size();++i) {
        U p=primes[i];
        if(p*u>limit) break;
        ps.push_back(p);
        visit(u*p,m*(p+1),ps);
        walk(u*p,m*(p+1),i+1,ps);
        ps.pop_back();
    }
}
int main(int argc,char**argv) {
    if(argc!=2) return 1;
    std::vector<bool> composite(limit+1);
    for(int p=3;p<=limit;p+=2) {
        if(composite[p]) continue;
        primes.push_back(p);
        if(U(p)*p<=limit) for(int k=p*p;k<=limit;k+=2*p) composite[k]=true;
    }
    std::vector<int> ps;
    walk(1,1,0,ps);
    std::ofstream rows(argv[1]);
    for(auto [u,p]:accepted) rows<<u<<' '<<p<<'\n';
    std::cout<<"Kernels "<<total<<" admitted "<<admitted<<" rows "<<accepted.size()
             <<" exact solutions "<<solutions<<" classes";
    for(int k:{1,3,5,7}) std::cout<<" "<<k<<":"<<classes[k];
    std::cout<<"\n";
}
