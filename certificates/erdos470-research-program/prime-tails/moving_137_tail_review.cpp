#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <vector>
using i64=std::int64_t;
using wide=__int128_t;
constexpr i64 scale=1000000000000000LL;
constexpr int y=40000000,z=1000000000;
i64 ceiling(wide x,i64 d){return (x+d-1)/d;}
int modpow(int a,int b,int q){
    i64 x=a%q,res=1;
    while(b){if(b%2)res=res*x%q;x=x*x%q;b/=2;}return res;
}
int main(int argc,char** argv){
    assert(argc==3);
    int bound=std::stoi(argv[2]),last=(bound-11)/20;
    std::array<bool,7> sq7{};std::array<bool,4159> sq4159{};
    for(int r=1;r<7;r++)sq7[r*r%7]=true;
    for(int r=1;r<4159;r++)sq4159[r*r%4159]=true;
    std::vector<char> small(31624,1);
    for(int p=2;p*p<31624;p++)if(small[p])
        for(int u=p*p;u<31624;u+=p)small[u]=0;
    std::vector<int> primes;
    for(int p=3;p<31624;p+=2)if(small[p])primes.push_back(p);
    constexpr int width=2000000;
    i64 kept=0,all=0,wheel=0;
    for(int low=y;low<z;low+=width){
        const int high=std::min(low+width,z);
        std::vector<char> live((high-low)/2,1);
        for(int p:primes){
            i64 first=std::max((i64)p*p,((i64)low/p+1)*p);
            if(first%2==0)first+=p;
            for(i64 i=first;i<high;i+=2*p)live[(i-low)/2]=0;
        }
        for(int i=0;i<(int)live.size();i++)if(live[i]){
            int q=low+2*i+1;
            ++all;
            bool qr=(q%8==1||q%8==7)^sq7[q%7]^sq4159[q%4159];
            if((all%8192)==0)assert(qr==(modpow(58226,(q-1)/2,q)==1));
            if(!qr)continue;
            ++kept;
            wheel+=ceiling((wide)scale*(z-q),(i64)q*z);
        }
    }
    std::vector<i64> cost(last+1);
    std::vector<char> clean(last+1,1);
    for(int q:{5,11,17}){
        const int mod=q*q,b=modpow(137,12,mod),step=modpow(137,20,mod);
        int d=1,v=step;
        while(v!=1){v=(i64)v*step%mod;d++;}
        int value=b;
        for(int t=0;t<d;t++){
            if(value==58226%mod)for(int j=t;j<=last;j+=d)clean[j]=0;
            value=(i64)value*step%mod;
        }
    }
    int q,d,t;std::ifstream f(argv[1]);assert(f);i64 nrows=0,hits=0;
    while(f>>q>>d>>t){
        ++nrows;
        assert(q<=y&&q>2&&q!=137&&935%q);
        if(t>last)continue;
        hits+=(last-t)/d+1;
        if(q<=150&&q!=67&&q!=73&&q!=107){
            for(int j=t;j<=last;j+=d)clean[j]=0;
        }else{
            const i64 add=ceiling(scale,q);
            for(int j=t;j<=last;j+=d)cost[j]+=add;
        }
    }
    assert(f.eof()&&nrows==583335);
    i64 maximum=-1,valid=0,exceed=0,at=0,topcost=0,topk=0;
    for(int j=0;j<=last;j++)if(clean[j]){
        ++valid;
        const int e=11+20*j;
        const i64 k=(21+2LL*(e+1))/14;
        const i64 value=cost[j]+wheel+ceiling((wide)k*scale,z);
        if((wide)935*value>=113*(wide)scale)++exceed;
        if(value>maximum){maximum=value;at=e;topcost=cost[j];topk=k;}
    }
    std::cout<<"{\"e_bound\":"<<bound<<",\"Y\":"<<y<<",\"Z\":"<<z<<",\"scale\":"<<scale
             <<",\"primes_in_interval\":"<<all<<",\"split_primes\":"<<kept<<",\"rounded_wheel\":"<<wheel
             <<",\"logs\":"<<nrows<<",\"hits\":"<<hits<<",\"rough\":"<<valid<<",\"maximum\":"<<maximum
             <<",\"exponent\":"<<at<<",\"small_contribution\":"<<topcost<<",\"K\":"<<topk<<",\"remaining\":"<<exceed<<"}\n";
}
