// Retain both endpoints of a consecutive run after exactly two or three arbitrary deletions.
#include <algorithm>
#include <cassert>
#include <cstdlib>
#include <iostream>
#include <string>
#include <vector>

using Int=__int128;
constexpr int V=9018009,Y=18034354;
const Int scale=Int(1)<<85,original=(Int(95)<<64)+4280073813880416755ULL;
std::string decimal(Int n) {
    if(n<0) return "-"+decimal(-n);
    std::string s; do {s.push_back('0'+n%10);n/=10;}while(n);
    return {s.rbegin(),s.rend()};
}
Int parse(const char*s) {Int a=0;while(*s) a=10*a+(*s++-'0');return a;}

struct Scan {
    std::vector<Int> weight,psum{0};
    Int target,placements=0,parents=0,near=0;
    Scan(Int t):target(t) {
        std::vector<bool> pr(Y+1,true);
        for(int p=2;p*p<=Y;++p) if(pr[p])
            for(int a=p*p;a<=Y;a+=p) pr[a]=false;
        for(int x=V+1;x<=Y;++x) if(pr[x]) {
            Int p=x;Int w=scale/p+scale/(2*p*p)+scale/(3*p*p*p);
            weight.push_back(w);psum.push_back(psum.back()+w);
        }
        assert(weight.size()==549830);
    }
    template<class Test> int cut(int lo,int hi,Test eligible) {
        while(lo<hi) {int mid=(lo+hi)/2;if(eligible(mid))hi=mid;else lo=mid+1;}
        return lo;
    }
    void run(int k,int h) {
        const int span=k+h,n=weight.size();
        Int choose=1;
        for(int j=1;j<=h;++j) choose=choose*(span-1-j)/j;
        placements+=choose*(n-span+1);
        Int lower=target-4*k-2,upper=target+2+k*(scale/(Int(V)*V*V)+2);
        assert(2*scale/(Int(Y)*Y)-1>upper-lower);
        auto sum=[&](int i){return psum[i+span]-psum[i];};
        int first=cut(0,n-span+1,[&](int i){return sum(i)-(psum[i+h+1]-psum[i+1])<=upper;});
        int after=cut(first,n-span+1,[&](int i){return sum(i)-(psum[i+span-1]-psum[i+span-1-h])<lower;});
        parents+=after-first;
        for(int i=first;i<after;++i) {
            int nfirst=h==2?1:span-3;
            for(int z=0;z<nfirst;++z) {
                // At h=3, the first of the three holes is fixed at offset z+1.
                int fixed=h==2?0:z+1;
                Int base=sum(i)-(fixed?weight[i+fixed]:0);
                int right=span-2;
                for(int left=fixed+1;left<right;++left) {
                    Int partial=base-weight[i+left];
                    while(right>left && partial-weight[i+right]>upper) --right;
                    if(right==left) break;
                    Int g=partial-weight[i+right];
                    if(g>=lower) {
                        ++near;
                        std::cout<<"near "<<i<<' '<<k<<' '<<h;
                        if(fixed) std::cout<<' '<<fixed;
                        std::cout<<' '<<left<<' '<<right<<' '<<decimal(g-target)<<'\n';
                    }
                }
            }
        }
    }
};
int main(int argc,char** argv) {
    if(argc<4) return 2;
    int h=std::atoi(argv[1]);assert(h==2 || h==3);
    int first=std::atoi(argv[2]),last=std::atoi(argv[3]);
    Scan s(argc>4?parse(argv[4]):original);
    for(int k=first;k<=last;++k) s.run(k,h);
    std::cout<<"totals "<<h<<' '<<first<<' '<<last<<' '<<decimal(s.placements)
             <<' '<<decimal(s.parents)<<' '<<decimal(s.near)<<'\n';
}
