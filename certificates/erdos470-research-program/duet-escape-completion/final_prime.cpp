#include "interval_union.hpp"
#include <stdexcept>

bool attainable(Z e, Z base, const std::vector<Span>& full, const std::vector<Span>& proper) {
    for(auto [lo,hi]:full) {
        if(lo>e) break;
        Z min_digit=(std::max<Z>(0,e-hi)+base-1)/base;
        Z max_digit=(e-lo)/base;
        if(min_digit>max_digit) continue;
        auto it=std::lower_bound(proper.begin(),proper.end(),min_digit,
            [](Span a,Z value){return a.second<value;});
        if(it!=proper.end() && it->first<=max_digit) return true;
    }
    return false;
}

int main() {
    Z c;
    int k;
    while(std::cin>>c>>k) {
        Z h=c,last=0;
        auto ds=divisors(c);
        for(int j=0;j<k;++j) {
            std::cin>>last;
            h*=last;
            auto size=ds.size();
            for(std::size_t i=0;i<size;++i) ds.push_back(last*ds[i]);
        }
        std::sort(ds.begin(),ds.end());
        std::vector<Span> proper{{0,0}},tmp;
        Z S=0;
        for(auto d:ds) {
            S+=d;
            if(d<h) add_divisor(proper,tmp,d);
        }
        Z deficit=2*h-S;
        if(deficit<=0) continue;
        auto full=proper;
        add_divisor(full,tmp,h);
        Z upper=(S-1)/deficit;
        Z tested=0,failed=0;
        for(std::size_t i=1;i<full.size();++i) {
            Z lo=full[i-1].second+1,hi=full[i].first-1;
            Z begin=std::max(last+1,(S-hi+deficit-1)/deficit);
            Z finish=(S-lo)/deficit;
            for(Z base=begin;base<=finish;++base) {
                if(base%2==0 || h%base==0) continue;
                Z excess=S-base*deficit;
                ++tested;
                if(!attainable(excess,base,full,proper)) {
                    ++failed;
                    std::cout<<"R "<<h<<' '<<base<<' '<<excess<<'\n';
                }
            }
        }
        // If the first power is deficient but some higher power reaches
        // perfection or abundance, exactly one integer base is possible.
        Z special=S/deficit+1;
        if(S%deficit && special>last && special%2 && h%special!=0) {
            Z K=2*h-deficit*special;
            if(K<=0) return 6;
            __int128 scale=special;
            int a=1;
            while(K*scale<S) {
                scale*=special;
                ++a;
            }
            auto numerator=K*scale-S;
            if(numerator%(special-1)!=0) return 7;
            Z e=static_cast<Z>(numerator/(special-1));
            if(e>=S || e<0 || a<2) return 8;
            auto position=std::lower_bound(full.begin(),full.end(),e,
                [](Span b,Z target){return b.second<target;});
            bool trivial=position!=full.end() && position->first<=e;
            bool certified=trivial;
            if(!trivial) {
                // As e<S, all digits greater than e can be omitted without
                // affecting the answer. Generate only proper divisor weights.
                std::vector<Z> weights;
                __int128 multiple=1;
                for(int j=0;j<=a && multiple<=e;++j) {
                    for(Z d:ds) {
                        if(j==a && d==h) continue;
                        if(d*multiple<=e) weights.push_back(static_cast<Z>(d*multiple));
                    }
                    multiple*=special;
                }
                std::sort(weights.begin(),weights.end());
                std::vector<Span> reached{{0,0}},work;
                for(Z d:weights) {
                    add_divisor(reached,work,d);
                    while(!reached.empty() && reached.back().first>e) reached.pop_back();
                    reached.back().second=std::min(reached.back().second,e);
                    if(reached.back().second==e) {certified=true;break;}
                }
            }
            std::cout<<"T "<<h<<' '<<special<<' '<<a<<' '<<e<<' '
                     <<trivial<<' '<<certified<<'\n';
        }
        std::cout<<"P "<<h<<' '<<last<<' '<<upper<<' '<<tested<<' '<<failed<<'\n';
    }
}
