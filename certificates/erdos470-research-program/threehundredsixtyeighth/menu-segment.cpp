// Exact odd segmented sieve of all affine triple menus for three D=6 cores.
// Emits only genuine prime triples in ascending (A,k,p,q,r) order.
#include <algorithm>
#include <cstdint>
#include <iostream>
#include <vector>
using u64=std::uint64_t;
using i128=__int128_t;

bool below_rho(u64 a,u64 k) {
    return (3*i128(k)+5*i128(a))*k < i128(a)*a;
}
u64 top_offset(u64 a) {
    u64 l=0,r=a;
    while (r-l>1) {
        u64 m=l+(r-l)/2;
        (below_rho(a,m) ? l : r)=m;
    }
    return l-l%12;
}
int main() {
    for (u64 a : {315ULL,1155ULL,815634435ULL}) {
        u64 cap=top_offset(a);
        if (cap<180) {
            std::cerr << a << " cap " << cap << " offsets 0 prime triples 0\n";
            continue;
        }
        const u64 low=a+178, high=a+cap+8;
        u64 root=0;
        while ((root+1)*(root+1)<=high) ++root;
        std::vector<bool> small(root+1,false),composite((high-low)/2+1,false);
        for (u64 p=3;p<=root;p+=2) if(!small[p]) {
            for(u64 m=p*p;m<=root;m+=2*p)small[m]=true;
            u64 start=std::max(p*p,((low+p-1)/p)*p);
            if(start%2==0)start+=p;
            for(u64 m=start;m<=high;m+=2*p)composite[(m-low)/2]=true;
        }
        u64 triples=0;
        for(u64 k=180;k<=cap;k+=12) {
            std::vector<u64> vals;
            for(u64 c : {0ULL,4ULL,6ULL,10ULL}) {
                u64 x=a+k-2+c;
                if(!composite[(x-low)/2])vals.push_back(x);
            }
            for(u64 i=0;i<vals.size();++i)
                for(u64 j=i+1;j<vals.size();++j)
                    for(u64 l=j+1;l<vals.size();++l) {
                        std::cout<<a<<' '<<k<<' '<<vals[i]<<' '<<vals[j]<<' '<<vals[l]<<'\n';
                        ++triples;
                    }
        }
        std::cerr<<a<<" cap "<<cap<<" offsets "<<(cap-180)/12+1<<" prime triples "<<triples<<'\n';
    }
}
