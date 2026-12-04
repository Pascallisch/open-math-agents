#include "interval_union.hpp"

int main() {
    Z n,e,c,p;
    int count;
    while(std::cin>>n>>e>>c>>count) {
        auto ds=divisors(c);
        for(int j=0;j<count;++j) {
            if(!(std::cin>>p)) return 2;
            auto size=ds.size();
            for(std::size_t i=0;i<size;++i) ds.push_back(ds[i]*p);
        }
        std::sort(ds.begin(),ds.end());
        if(ds.back()!=n || std::adjacent_find(ds.begin(),ds.end())!=ds.end()) return 3;
        ds.pop_back();
        std::vector<Span> curr{{0,0}},next;
        Z total=0;
        for(Z d:ds) {
            add_divisor(curr,next,d);
            total+=d;
        }
        if(total-n!=e || e<=0 || curr.back().second!=total) return 4;
        bool covers=false;
        Z fringe=(total+1)/2, gaps=0;
        for(auto span:curr) {
            if(span.first<=e && e<=span.second) covers=true;
            if(span.first<=total/2 && span.second>=(total+1)/2) fringe=span.first;
            gaps+=span.second-span.first+1;
        }
        if(!covers) {std::cerr<<"Candidate "<<n<<" excess "<<e<<"\n";return 5;}
        std::cout<<n<<' '<<e<<' '<<fringe<<' '<<(total+1-gaps)<<' '<<curr.size()<<'\n';
    }
}
