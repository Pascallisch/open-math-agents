#include <gmpxx.h>
#include <algorithm>
#include <array>
#include <cassert>
#include <cmath>
#include <iostream>
#include <utility>
#include <vector>
using Big=mpz_class;
using Word=unsigned long;

struct Count {
    unsigned long long visited=0, terminals=0, exponent_tests=0;
    unsigned depth=0;
    Word max_bound=0;
};
struct Search {
    unsigned width, cap;
    std::vector<std::pair<Word,unsigned>> chosen;
    std::vector<Word> trial{2,3};
    Count count;
    bool prime(Word p) {
        if (p<3||p%2==0)return p==2;
        for (Word c=trial.back()+2; trial.back()<=p/trial.back();c+=2) {
            bool good=true;
            for (Word t:trial) { if(t>c/t)break; if(c%t==0){good=false;break;} }
            if(good)trial.push_back(c);
        }
        for (Word t:trial) {if(t>p/t)break; if(p%t==0)return false;}return true;
    }
    static Word as_word(const Big& b) {assert(b>=0 && b.fits_ulong_p());return b.get_ui();}
    static Big power(const Big& p,unsigned e) {
        Big x;mpz_pow_ui(x.get_mpz_t(),p.get_mpz_t(),e);return x;
    }
    void finish(const Big& n,const Big& S,Word last,bool has_euler,unsigned slack) {
        ++count.terminals;
        Big D=2*n-S;
        unsigned min_exp=has_euler?2:1, step=has_euler?2:4;
        for(unsigned e=min_exp;e<=min_exp+2*slack;e+=step) {
            Big q;
            if(e==1) q=(S-8)/D;else q=S/D+1;
            if(q<=last || q==7 || (q==5 && n%3==0) || (!has_euler && q%4!=1))continue;
            ++count.exponent_tests;
            Big qpow=power(q,e);
            if(S*((q*qpow-1)/(q-1))==2*n*qpow+8){
                // Conservatively report even if q turns out composite.
                std::cout<<"Possible hit with final q="<<q<<"^"<<e<<", prefix";
                for(auto [p,a]:chosen)std::cout<<" "<<p<<"^"<<a;
                std::cout<<std::endl; std::abort();
            }
        }
    }
    void walk(const Big& n,const Big& S,Word last,bool has_euler,unsigned slack) {
        ++count.visited;count.depth=std::max(count.depth,static_cast<unsigned>(chosen.size()));
        unsigned left=width-chosen.size();
        Big D=2*n-S;if(D<=0)return;
        if(left==1){finish(n,S,last,has_euler,slack);return;}
        Word lower=std::max(last+1, as_word(S/D)+1);
        Word upper=as_word((2*left*n-1)/D);
        count.max_bound=std::max(count.max_bound,upper);
        for(Word p=lower|1;p<=upper;p+=2) {
            if (p==7 || (p==5 && n%3==0) || !prime(p) || mpz_divisible_ui_p(S.get_mpz_t(),p))continue;
            for(unsigned mode=0;mode<=1;++mode) {
                const bool euler=mode==1;
                if(euler&&(has_euler||p%4!=1))continue;
                unsigned initial=euler?1:2;
                for(unsigned a=initial;a<=initial+2*slack;a+=(euler?4:2)) {
                    Big pw;mpz_ui_pow_ui(pw.get_mpz_t(),p,a);
                    Big sigma=(pw*p-1)/(p-1);
                    bool ok=true;
                    for(auto [r,unused]:chosen) {if(mpz_divisible_ui_p(sigma.get_mpz_t(),r)){ok=false; break;}}
                    if(!ok)continue;
                    chosen.emplace_back(p,a);
                    walk(n*pw,S*sigma,p,has_euler||euler,slack-(a-initial)/2);
                    chosen.pop_back();
                }
            }
        }
    }
    void run() {
        assert(cap>=2*width-1 && cap%2);
        walk(1,1,1,false,(cap-(2*width-1))/2);
        std::cout<<"cap "<<cap<<" width "<<width<<" visits "<<count.visited<<" max_depth "<<count.depth
                 <<" final_prefixes "<<count.terminals<<" terminal_powers "<<count.exponent_tests
                 <<" max_enumeration_bound "<<count.max_bound<<std::endl;
    }
};
int main(int argc,char**argv) {
    assert(argc==2||argc==3);auto c=static_cast<unsigned>(std::stoul(argv[1]));
    for(unsigned w=6;2*w-1<=c;++w) {
        if(argc==3&&w!=std::stoul(argv[2]))continue;
        Search r{w,c};r.run();
    }
}
