#include <gmpxx.h>
#include <algorithm>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <vector>
#include <stdexcept>

using Z = mpz_class;
struct Axis { Z p, next; };
struct Box { Z n, s, top, bottom, fixed; std::vector<Axis> axes; };
struct Run {
    unsigned long target;
    std::uint64_t first_primes=0, panels=0, leaves=0, hits=0;
    std::vector<bool> prime;
    Run(unsigned long e, unsigned long limit):target(e),prime(limit+1,true) {
        prime[0]=prime[1]=false;
        for(unsigned long p=2;p*p<=limit;++p) if(prime[p])
            for(unsigned long d=p*p;d<=limit;d+=p) prime[d]=false;
    }
    bool compatible(const Box& b) const {
        Z g;mpz_gcd(g.get_mpz_t(),b.fixed.get_mpz_t(),b.n.get_mpz_t());
        return g<=target && target%g.get_ui()==0 && (!(target%2) || mpz_odd_p(b.fixed.get_mpz_t()));
    }
    bool possible_prime(const Z& n) const {
        if(n.fits_ulong_p() && n.get_ui()<prime.size())return prime[n.get_ui()];
        return mpz_probab_prime_p(n.get_mpz_t(),18)!=0;
    }
    template<class Visit>
    void split(const Box& b,Visit visit) {
        auto it=std::min_element(b.axes.begin(),b.axes.end(),[](const Axis& x,const Axis& y){return x.next<y.next;});
        auto i=it-b.axes.begin();auto p=it->p;Z v=it->next, block=(v-1)/(p-1);
        Box child=b; child.axes.erase(child.axes.begin()+i);
        child.top*=v-1;child.bottom*=v;child.fixed*=block;
        visit(child);
        if(mpz_divisible_p(b.fixed.get_mpz_t(),p.get_mpz_t()) && Z(target)%p!=0)return;
        child=b;
        Z updated=block;
        unsigned steps=target%2?2:1;
        for(unsigned k=0;k<steps;++k){child.axes[i].next*=p;child.n*=p;updated=1+p*updated;}
        child.s=b.s/block*updated;
        visit(child);
    }
    void fixed_last(const Box& b) {
        ++leaves;
        if(!compatible(b) || b.top<=2*b.bottom || b.s>2*b.n+target)return;
        if(b.s==2*b.n+target){++hits;std::cout<<"HIT "<<b.n<<" "<<target<<std::endl;return;}
        if(b.axes.empty())return;
        split(b,[&](const Box& child){fixed_last(child);});
    }
    void attach(const Box& b,const Z& r,Box& child) {
        child=b;Z power=(target%2)?r*r:Z(r);
        child.n*=power;child.s*=(power*r-1)/(r-1);child.top*=r;child.bottom*=r-1;
        child.axes.push_back({r,power*r});
    }
    void panel(const Box& b,unsigned long q,const Z& lower,const Z& ceiling) {
        ++panels;
        if(!compatible(b) || b.s>=2*b.n)return;
        Z d=2*b.n-b.s, near=(b.s-target+d-1)/d, lo=std::max(near,lower),hi=ceiling;
        if(b.top<2*b.bottom){
            Z bound=(2*b.bottom-1)/(2*b.bottom-b.top);
            if(hi==0 || bound<hi)hi=bound;
        }
        if(hi>0 && hi<lo)return;
        if(hi>0 && (hi-lo<=15 || b.axes.empty())) {
            if(mpz_even_p(lo.get_mpz_t()))++lo;
            for(Z r=lo;r<=hi;r+=2) {
                if(b.top*r<=2*b.bottom*(r-1) || !possible_prime(r))continue;
                if(mpz_divisible_p(b.fixed.get_mpz_t(),r.get_mpz_t()) && r>target)continue;
                Box child;attach(b,r,child);
                fixed_last(child);
            }
            return;
        }
        if(b.axes.empty())throw std::runtime_error("unbounded prime interval with no axes");
        split(b,[&](const Box& child){panel(child,q,lo,hi);});
    }
};
int main(int argc,char** argv) {
    if(argc!=5)return 2;
    unsigned long target=std::stoul(argv[2]),limit=std::stoul(argv[3]);
    Run result(target,limit);std::ifstream in(argv[1]);std::ofstream log(argv[4]);
    if(!in || !log)return 3;
    unsigned long small[]={3,5,7,11,13,17,19,23,29,31};
    Box b;unsigned id=0;
    while(in>>b.n>>b.s>>b.top>>b.bottom>>b.fixed) {
        unsigned e[10],mask;for(auto& a:e)in>>a;in>>mask;if(!in)return 4;
        b.axes.clear();
        for(size_t i=0;i<10;i++)if(mask&(1<<i)){Z v;mpz_ui_pow_ui(v.get_mpz_t(),small[i],e[i]+1);b.axes.push_back({small[i],v});}
        Z lower=b.s/(2*b.n-b.s)+1,upper=(4*b.bottom-1)/(2*b.bottom-b.top);
        if(upper>limit)upper=limit; // Restrict the first exterior prime to the requested interval.
        for(unsigned long q=std::max(131072UL,lower.get_ui());lower<=upper && q<=upper.get_ui();++q){
            if(!result.prime[q] || b.top*q*q<=2*b.bottom*(q-1)*(q-1))continue;
            Box child;result.attach(b,Z(q),child);
            ++result.first_primes;result.panel(child,q,Z(q+1),0);
        }
        log<<id++<<" "<<result.first_primes<<" "<<result.panels<<" "<<result.leaves<<" "<<result.hits<<std::endl;
    }
    std::cout<<"complete "<<id<<" "<<result.first_primes<<" "<<result.panels<<" "<<result.leaves<<" "<<result.hits<<std::endl;
}
