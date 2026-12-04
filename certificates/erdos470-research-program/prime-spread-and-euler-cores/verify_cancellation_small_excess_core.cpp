// Independent smallest-factor table and exact deficiency recurrence on all eligible square roots.
#include <array>
#include <cstdint>
#include <iostream>
#include <stdexcept>
#include <vector>
using W=std::uint64_t;
using Z=__int128_t;

Z geom(W p,unsigned m) {
    Z power=1;
    for(unsigned i=0;i<m;++i) power*=p;
    return (power-1)/(p-1);
}
int main(int argc,char** argv) {
    if(argc!=2) return 2;
    const W cap=std::stoull(argv[1]),top=cap/3;
    if(!cap || cap>1000000000) return 2;
    std::vector<unsigned short> smallest(top/2+1);
    for(W p=3;p*p<=top;p+=2) if(!smallest[p/2]) {
        for(W m=p*p;m<=top;m+=2*p) if(!smallest[m/2]) smallest[m/2]=p;
    }
    W inputs=0,deficient=0;
    std::array<W,2> single{},higher{};
    for(W r=1;r<=top;r+=2) {
        if(r%5==0) continue;
        W divisor=r,s=3*r;
        unsigned three=1;
        while(divisor%3==0) {divisor/=3;++three;}
        Z sig=geom(3,2*three+1);
        while(divisor>1) {
            W p=smallest[divisor/2];
            if(!p) p=divisor;
            unsigned exponent=0;
            do {divisor/=p;++exponent;} while(divisor%p==0);
            sig*=geom(p,2*exponent+1);
        }
        ++inputs;
        const Z twice=2*Z(s)*s,delta=twice-sig;
        if(delta<=0) continue;
        ++deficient;
        for(unsigned i=0;i<2;++i) {
            const W D=i==0?24:8;
            if((twice+D)%delta==0) ++single[i];
        }
        const Z q=twice/delta;
        if(q<13 || q%4!=1 || q*delta==twice) continue;
        Z gap=delta;
        for(unsigned e=1;gap>0;++e) {
            gap=q*gap-sig;
            if(e>=5 && e%4==1) {
                if(gap==24) ++higher[0];
                if(gap==8) ++higher[1];
            }
        }
    }
    std::cout<<"limit "<<cap<<" roots "<<inputs<<" deficient "<<deficient
             <<" singleton quotients "<<single[0]<<' '<<single[1]
             <<" higher Euler powers "<<higher[0]<<' '<<higher[1]<<'\n';
}
