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
    std::vector<Big> odd_sums;
    std::vector<Word> sieve_primes;
    Word sieved_to=1;
    void base_sieve(Word limit) {
        if(limit<=sieved_to)return;
        Word top=std::max<Word>(limit, 2*sieved_to);
        std::vector<char> isprime(top+1,1);
        for(Word i=2;i<=top/i;++i)if(isprime[i])
            for(Word j=i*i;j<=top;j+=i)isprime[j]=0;
        sieve_primes.clear();
        for(Word i=2;i<=top;i++)if(isprime[i])sieve_primes.push_back(i);
        sieved_to=top;
    }
    template<class Visit>void prime_interval(Word low, Word high, Visit emit) {
        if(low>high)return;
        if(high<3000 || high-low<64){
            for(Word p=low|1;p<=high;p+=2)if(prime(p))emit(p);
            return;
        }
        Word rt=static_cast<Word>(sqrtl(high))+1;
        base_sieve(rt);
        for(Word l=low; l<=high;){
            Word r=std::min(high,l+131071); std::vector<char> sieve(r-l+1,1);
            for(Word p:sieve_primes) {
                if(p>r/p)break;
                Word first=std::max(p*p,((l+p-1)/p)*p);
                for(Word j=first;j<=r;j+=p)sieve[j-l]=0;
            }
            for(Word p=l|1;p<=r;p+=2)if(sieve[p-l])emit(p);
            l=r+1;
        }
    }
    static bool residue(Word special, const Big& block) {
        Big a=-Big(special);
        return mpz_jacobi(a.get_mpz_t(),block.get_mpz_t())==1;
    }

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
    void finish(const Big& n,const Big& S,Word last,Word special,unsigned slack) {
        ++count.terminals;
        Big D=2*n-S;
        unsigned min_exp=special?2:1, step=special?2:4;
        for(unsigned e=min_exp;e<=min_exp+2*slack;e+=step) {
            Big q;
            if(e==1) q=(S-8)/D;else q=S/D+1;
            if(q<=last || q==7 || (q==5 && n%3==0) || (!special && q%4!=1))continue;
            Big target=S-8;
            if(!mpz_divisible_p(target.get_mpz_t(),q.get_mpz_t()))continue;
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
    void walk(const Big& n,const Big& S,Word last,Word special,unsigned slack) {
        ++count.visited;count.depth=std::max(count.depth,static_cast<unsigned>(chosen.size()));
        unsigned left=width-chosen.size();
        Big D=2*n-S;if(D<=0)return;
        if(left==1){finish(n,S,last,special,slack);return;}
        Word lower=std::max(last+1, as_word(S/D)+1);
        Word upper=as_word((2*left*n-1)/D);
        count.max_bound=std::max(count.max_bound,upper);
        prime_interval(lower,upper,[&](Word p){
            if(p==7 || (p==5 && n%3==0) || mpz_divisible_ui_p(S.get_mpz_t(),p))return;
            for(unsigned mode=0;mode<=1;++mode) {
                const bool euler=mode==1;
                if(euler&&(special||p%4!=1))continue;
                if(euler){
                    bool clean=true;
                    for(const Big &block:odd_sums)if(!residue(p,block)){clean=false;break;}
                    if(!clean)continue;
                }
                unsigned initial=euler?1:2;
                for(unsigned a=initial;a<=initial+2*slack;a+=(euler?4:2)) {
                    if(euler) {
                        unsigned b=(a+1)/2;
                        bool ok=true;
                        for(unsigned h=3;h<=b;h+=2)if(b%h==0 && h%4!=1){ok=false;break;}
                        if(!ok)continue;
                    }
                    Big pw;mpz_ui_pow_ui(pw.get_mpz_t(),p,a);
                    Big sigma=(pw*p-1)/(p-1);
                    bool ok=true;
                    for(auto [r,unused]:chosen) {if(mpz_divisible_ui_p(sigma.get_mpz_t(),r)){ok=false; break;}}
                    if(!ok)continue;
                    Big odd=sigma;
                    if(euler) odd/=2;
                    if((special||euler) && !residue(euler?p:special,odd))continue;
                    odd_sums.push_back(odd);
                    chosen.emplace_back(p,a);
                    walk(n*pw,S*sigma,p,euler?p:special,slack-(a-initial)/2);
                    chosen.pop_back();
                    odd_sums.pop_back();
                }
            }
        });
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
