// Independent exact census of both shifted 5/4 equations by cofactor and one terminal power.
#include <algorithm>
#include <array>
#include <cstdint>
#include <cstdlib>
#include <iostream>
#include <numeric>
#include <vector>
using U=std::uint64_t;
using S=std::int64_t;
using W=__uint128_t;

bool locally(U h) {
    for(U b:{3,5,7,11,29}) if(h%b==0)return false;
    return h%221!=0;
}
bool prime(U n) {
    if(n<2)return false;
    if(n%2==0)return n==2;
    for(U a=3;a*a<=n;a+=2)if(n%a==0)return false;
    return true;
}
struct Stats {U affine=0,nonlinear=0,integer_linear=0,integer_nonlinear=0,hits=0;};
// Exact equality of the desired truncated geometric series, returning the corresponding exponent.
unsigned exponent(U z,U p){
    unsigned e=0;
    while(z){if(z%p!=1)return 0;z=(z-1)/p;++e;}
    return e;
}
void evaluate(U h,U sigma,S t, Stats& out){
    S d=S(5*h)-S(4*sigma);
    if(d<=0)return;
    auto record=[&](U p,unsigned a){
        if(p<13||!(p&1)||!locally(p)||h%p==0||(p==13&&h%17==0)||(p==17&&h%13==0)||!prime(p))return;
        ++out.hits;std::cout<<"HIT "<<t<<" "<<h<<" "<<sigma<<" "<<p<<" "<<a<<std::endl;
    };
    S numerator=S(4*sigma)+t;
    if(numerator>0&&numerator%d==0){++out.integer_linear;U p=numerator/d;if(p>=13){++out.affine;record(p,1);}}
    if(d<=t)return;
    U p=5*h/d,gap=5*h%U(d);
    if(p<13||gap==0||U(d-t)%gap!=0)return;
    U z=U(d-t)/gap;
    if(z<=p)return;
    ++out.integer_nonlinear;
    unsigned a=exponent(z,p);
    if(a>=2){++out.nonlinear;record(p,a);}
}
int main(int argc,char**argv){
    if(argc!=2)return 2;
    const int cap=std::stoi(argv[1]);const int chunk=150000;
    std::vector<int> primes;
    std::vector<bool> good(100001,true);
    for(int p=2;p<100000;p++)if(good[p]){primes.push_back(p);if(p<=316)for(int z=p*p;z<100000;z+=p)good[z]=false;}
    U n=0,admitted=0,sumsigma=0,sumh=0,hash=14695981039346656037ULL,done=0;
    std::array<Stats,2> stats{};
    for(int lo=1;lo<=cap;lo+=2*chunk){
        int hi=std::min(cap,lo+2*chunk-2),size=(hi-lo)/2+1;
        std::vector<U> sig(size,1);std::vector<unsigned> rem(size);
        for(int i=0;i<size;i++)rem[i]=lo+2*i;
        for(int p:primes){
            if(p==2)continue;if(U(p)*p>U(hi))break;
            // Mark multiples by the exponent of each sieving prime instead of trial dividing each cofactor.
            U pw=p,prev=1;
            while(pw<=U(hi)){
                U first=(lo+pw-1)/pw;if(!(first&1))++first;
                U f=prev+pw;
                for(U q=first*pw;q<=U(hi);q+=2*pw){
                    int i=(q-lo)/2;rem[i]/=p;sig[i]=sig[i]/prev*f;
                }
                prev=f;pw*=p;
            }
        }
        for(int i=0;i<size;i++){
            U h=lo+2*i,s=sig[i];++n;if(!locally(h))continue;
            if(rem[i]>1)s*=U(rem[i])+1;
            ++admitted;sumsigma+=s;sumh+=h;hash^=h;hash*=1099511628211ULL;hash^=s;hash*=1099511628211ULL;
            evaluate(h,s,1,stats[0]);evaluate(h,s,-5,stats[1]);
        }
        if(++done%500==0)std::cout<<"checkpoint "<<hi<<" "<<admitted<<" "<<hash<<"\n";
    }
    std::cout<<"cap "<<cap<<" odd "<<n<<" menu "<<admitted<<" sum_h "<<sumh<<" sum_sigma "<<sumsigma<<" fnv64 "<<hash<<"\n";
    for(int i=0;i<2;i++){auto z=stats[i];std::cout<<"t "<<(i?-5:1)<<" integer_linear "<<z.integer_linear<<" linear_above_12 "<<z.affine<<" nonlinear_ratio "<<z.integer_nonlinear<<" nonlinear_geometry "<<z.nonlinear<<" prime_hits "<<z.hits<<"\n";}
}
