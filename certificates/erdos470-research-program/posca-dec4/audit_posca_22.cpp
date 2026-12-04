// Prefix generation is separate. Sieve all distinct penultimate primes and test the unique last quotient.
#include <algorithm>
#include <cassert>
#include <cstdint>
#include <iostream>
#include <map>
#include <string>
#include <utility>
#include <vector>
#include <gmpxx.h>
struct Job {int c,k,lo,hi; mpz_class a,b; std::string prefix;};
struct Counts {int64_t regions=0,low=0,high=0,integer=0;};
int main() {
    std::vector<Job> jobs;int maxp=1;
    Job j;
    while(std::cin>>j.c>>j.k>>j.a>>j.b>>j.lo>>j.hi>>j.prefix){jobs.push_back(j);maxp=std::max(maxp,j.hi);}
    std::vector<bool> composite(maxp/2+1);
    for(int p=3;int64_t(p)*p<=maxp;p+=2)if(!composite[p/2])
        for(int64_t v=int64_t(p)*p;v<=maxp;v+=2*p)composite[v/2]=true;
    std::map<std::pair<int,int>,Counts> sums;
    for(const Job& j:jobs){
        auto& stats=sums[{j.c,j.k}];++stats.regions;int64_t interval=0;
        for(int p=j.lo|1;p<=j.hi;p+=2){
            if(composite[p/2])continue;
            ++interval;++(p<=10000000?stats.low:stats.high);
            auto pp=static_cast<unsigned long>(p)*p;
            mpz_class a=j.a*(pp+p+1),b=j.b*pp,d=b-a;
            if(d<=0)continue;
            mpz_class q=a/d+1;
            if(q>p && q*(d*q-a)==a-1){
                ++stats.integer;std::cout<<"integer "<<j.c<<" "<<j.k<<" "<<j.prefix<<","<<p<<","<<q<<"\n";
            }
        }
        if(j.hi>10000000)std::cout<<"high region "<<j.c<<" "<<j.k<<" "<<j.prefix<<" "<<j.lo<<" "<<j.hi<<" "<<interval<<"\n";
    }
    for(auto [key,s]:sums)std::cout<<"result "<<key.first<<" "<<key.second<<" "<<s.regions<<" "<<s.low<<" "<<s.high<<" "<<s.integer<<"\n";
}
