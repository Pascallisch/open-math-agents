#include <gmpxx.h>
#include <algorithm>
#include <cassert>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <vector>
using Z=mpz_class;
using Count=unsigned long long;
bool prime(int x){for(int d=2;d*d<=x;d++)if(x%d==0)return false;return x>1;}
struct Power{Z n,s;int e;};
Z pow10(int d){Z a;mpz_ui_pow_ui(a.get_mpz_t(),10,d);return a;}
std::vector<Power> powers(int p,const Z& lim,const Z& minimum,const Z& lambda){
    std::vector<Power> out;Z x=1,s=1;
    for(int a=1;;a++){
        x*=p;if(x>lim)break;
        s=s*p+1;
        if(x*lambda>=minimum)out.push_back({x,s,a});
    }return out;
}
int main(int argc,char** argv){
    assert(argc==5);const int bound=std::stoi(argv[1]),digits=std::stoi(argv[2]),ld=std::stoi(argv[3]);
    std::ofstream audit(argv[4]);const Z lim=pow10(digits),lambda=pow10(ld);
    std::vector<int> primes;
    for(int v=3;v<=bound;v+=2)if(prime(v)&&(v>150||v==67||v==73||v==107||v==137))primes.push_back(v);
    Count count=0,rejected=0,full=0,small=0,large=0;int emin=1000;
    Z gcd,inv,unused,mod,coef,base,lowest,highest,scaled,cut;
    for(int i=0;i<(int)primes.size();i++){
        int p=primes[i];
        for(int j=i+1;j<(int)primes.size();j++){
            int q=primes[j];Z hmin=1;int k=0;
            for(int t:primes)if(t!=p&&t!=q&&k<20){hmin*=t;k++;}
            assert(k==20);
            const auto xp=powers(p,lim,hmin,lambda),yp=powers(q,lim,hmin,lambda);
            if(!xp.empty()&&!yp.empty())emin=std::min({emin,xp[0].e,yp[0].e});
            for(const auto& x:xp){
                const bool badx=mpz_divisible_ui_p(x.s.get_mpz_t(),q)||mpz_divisible_ui_p(x.s.get_mpz_t(),11);
                for(const auto& y:yp){
                    count++;
                    if(badx||mpz_divisible_ui_p(y.s.get_mpz_t(),p)||mpz_divisible_ui_p(y.s.get_mpz_t(),11)){rejected++;continue;}
                    mod=48*x.s*y.s;coef=55*x.n*y.n;
                    mpz_gcdext(gcd.get_mpz_t(),inv.get_mpz_t(),nullptr,coef.get_mpz_t(),mod.get_mpz_t());
                    if(!mpz_divisible_p(Z(25).get_mpz_t(),gcd.get_mpz_t())){rejected++;continue;}
                    full++;
                    mod/=gcd;scaled=25/gcd;base=-(scaled*inv);
                    mpz_mod(base.get_mpz_t(),base.get_mpz_t(),mod.get_mpz_t());
                    if(base==0)base=mod;
                    cut=lambda*(x.n<y.n?x.n:y.n);
                    assert(mod>cut);
                    if(base>cut)continue;
                    small++;if(base>=hmin)large++;
                    std::cout<<"ARITH "<<p<<" "<<q<<" "<<x.e<<" "<<y.e<<" "<<base<<"\n";
                }
            }
        }
        audit<<p<<" "<<count<<"\n";
    }
    std::cout<<"bound "<<bound<<" digits "<<digits<<" lambda_exp "<<ld<<" total "<<count<<" pre_or_gcd_excluded "<<rejected<<" inversions "<<full<<" within_h_cap "<<small<<" within_rank "<<large<<" min_exponent "<<emin<<"\n";
}
