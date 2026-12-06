#include <cassert>
#include <cstdint>
#include <iostream>
#include <vector>
using u64 = uint64_t;
using u128 = __uint128_t;
constexpr u64 B=200000000000000ULL;
constexpr u64 CAP=5*B/8;
constexpr u64 XMAX=3100868;
constexpr u64 Q=95367431640625ULL;  // 5^20
constexpr u128 L=(u128)100000000000000ULL*100000000000000ULL;

int main() {
    assert(13*XMAX*XMAX<=CAP && 13*(XMAX+1)*(XMAX+1)>CAP);
    std::vector<uint32_t> factor(XMAX+1);
    for (u64 p=3;p*p<=XMAX;p+=2) if (!factor[p])
        for (u64 n=p*p;n<=XMAX;n+=2*p) if (!factor[n]) factor[n]=p;
    u64 powers=0,tallpowers=0;
    assert((u64)46415*46415*46415<=B/2-1 && (u64)46416*46416*46416>B/2-1);
    for (u64 p=3;p<=46415;p+=2) if (!factor[p]) {
        u64 q=p*p*p;
        int a=3;
        while(q<=B/2-1) {
            ++powers;
            if((u128)p*q*q>=(u128)(p-1)*L) {
                std::cout<<"tall power "<<p<<' '<<a<<' '<<q<<'\n';
                assert(p==5 && a==20 && q==Q);
                ++tallpowers;
            }
            if(q>(B/2-1)/p) break;
            q*=p;
            ++a;
        }
    }
    assert(tallpowers==1);
    std::vector<u64> sig(XMAX+1);
    for(u64 x=1;x<=XMAX;x+=2) {
        u64 y=x,s=1;
        while(y>1) {
            const u64 p=factor[y]?factor[y]:y;
            u64 ps=1,t=1;
            do {y/=p;t*=p;ps+=t;t*=p;ps+=t;} while(y%p==0);
            s*=ps;
        }
        sig[x]=s;
    }
    u64 xchecks=0, integrals=0, reps=0, solutions=0;
    auto hit = [&](u64 r,int b,u64 x,u64 A,u64 s) {
        assert(5*s==8*A+2);
        assert(A%5!=0 && x%r!=0);
        ++solutions;
        std::cout << "SIGMA HIT " << r << ' ' << b << ' ' << x << ' ' << A << '\n';
    };
    for(u64 x=1;x<=XMAX;x+=2) if(x%5!=0) {
        ++xchecks;
        const u64 S=5*sig[x];
        if(8*x*x<=S) continue;
        const u64 d=8*x*x-S;
        if((S-2)%d!=0) continue;
        const u64 r=(S-2)/d;
        if(r<13 || r%4!=1 || r>CAP/(x*x) || x%r==0) continue;
        const u64 A=x*x*r;
        if((u128)A*Q<L) continue;
        ++integrals;
        bool prime=true;
        for(u64 d0=3;d0<=r/d0;d0+=2) if(r%d0==0) {prime=false;break;}
        if(prime) hit(r,1,x,A,sig[x]*(r+1));
    }
    assert((u128)302875106592253ULL>CAP);  // 13^13
    for(u64 r=13;r*r*r*r*r<=CAP;r+=4) if(!factor[r]) {
        u64 R=r, T=r+1;
        for(int b=2;b<=9;++b) {
            if(R>CAP/r) break;
            R*=r;
            T+=R;
            if(b!=5 && b!=9) continue;
            for(u64 x=1;x*x<=CAP/R;x+=2) {
                if(x%5==0 || x%r==0) continue;
                const u64 A=x*x*R;
                if((u128)A*Q<L) continue;
                ++reps;
                const u64 s=sig[x]*T;
                if(5*s==8*A+2) hit(r,b,x,A,s);
            }
        }
    }
    std::cout<<"a_ge_3_prime_powers="<<powers<<" tall_powers="<<tallpowers
             <<" singleton_square_parts="<<xchecks<<" integral_singleton_high="<<integrals
             <<" repeated_high_pairs="<<reps<<" sigma_solutions="<<solutions<<'\n';
    return solutions!=0;
}
