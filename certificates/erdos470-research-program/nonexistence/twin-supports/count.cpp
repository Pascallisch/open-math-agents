#include <algorithm>
#include <array>
#include <cmath>
#include <cstdint>
#include <cstdlib>
#include <fstream>
#include <iostream>
#include <string>
#include <vector>

using U64 = std::uint64_t;
constexpr U64 scale = 1000000000000000ULL;
constexpr std::array<int,12> early{72,102,192,282,312,522,822,1032,1152,1452,1872,2082};

U64 ceil_recip(U64 d) { return (scale + d - 1) / d; }
bool blocked(int center,int p) {
    int rem=center%p;
    return rem==0 || rem==p-2;
}

int main(int argc,char** argv) {
    if(argc!=3) return 1;
    int bound=std::stoi(argv[1]);
    if(bound<3000||bound>2000000000) return 2;
    std::ofstream out(argv[2]);
    if(!out) return 3;
    int limit=bound+2;
    std::vector<int> small;
    for(int n=3;n<=limit/n;n+=2) {
        bool prime=true;
        for(int p:small) { if(p>n/p) break; if(n%p==0){prime=false;break;} }
        if(prime) small.push_back(n);
    }
    U64 brun_floor=0, twins=0, eligible=0;
    std::array<U64,1<<early.size()> hist{};
    constexpr int cells=1<<18;
    std::vector<unsigned char> composite(cells);
    int previous=0;
    for(int low=3;low<=limit;low+=2*cells) {
        int high=std::min(limit,low+2*cells-2);
        std::fill(composite.begin(),composite.end(),0);
        for(int p:small) {
            if(p>high/p) break;
            int first=std::max(p*p,((low+p-1)/p)*p);
            if(first%2==0) first+=p;
            for(int i=(first-low)/2;i<=(high-low)/2;i+=p) composite[i]=1;
        }
        for(int i=0;i<=(high-low)/2;++i) {
            if(composite[i]) continue;
            int p=low+2*i;
            if(previous!=0 && p==previous+2) {
                int c=p-1;
                ++twins;
                brun_floor+=scale/previous+scale/p;
                if(c>8 && !blocked(c,5) && !blocked(c,7)) {
                    if(eligible<early.size() && early[eligible]!=c) return 4;
                    ++eligible;
                    if(c>early.back()) {
                        unsigned mask=0;
                        for(unsigned j=0;j<early.size();++j)
                            if(blocked(c,early[j]-1)||blocked(c,early[j]+1)) mask|=(1U<<j);
                        hist[mask]+=ceil_recip(c-2)+ceil_recip(c);
                    }
                }
            }
            previous=p;
        }
    }
    out<<bound<<' '<<twins<<' '<<eligible<<' '<<brun_floor<<' '<<scale<<'\n';
    for(unsigned mask=0;mask<hist.size();++mask) if(hist[mask]) out<<mask<<' '<<hist[mask]<<'\n';
}
