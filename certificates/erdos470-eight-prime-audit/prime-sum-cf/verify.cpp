#include <algorithm>
#include <array>
#include <cstdint>
#include <cstdlib>
#include <gmpxx.h>
#include <iostream>
#include <string>
#include <vector>

using I = uint64_t;
using Wide = unsigned __int128;
constexpr I M = 815634435, S = 2*M-6, XHI=864422822, YHI=917238237, AHI=1729262352;
constexpr I THI=3262537487, WHI=4893805406, UMAX=THI+WHI+1;
struct Counts { I xy=0, triples=0, local=0, rows=0, convergents=0, projections=0, hits=0; };

std::vector<char> odd_sieve(I low,I high){
    std::vector<char> table((high-low)/2+1,1);
    for(I p=3;p*p<=high;p+=2){
        bool ok=true;
        for(I d=3;d*d<=p;d+=2) if(p%d==0){ok=false;break;}
        if(!ok)continue;
        I n=low+(p-low%p)%p;
        if(n%2==0)n+=p;
        for(;n<=high;n+=2*p)table[(n-low)/2]=0;
    }
    return table;
}

mpz_class big(Wide x) {
    mpz_class result;
    mpz_import(result.get_mpz_t(),1,-1,sizeof(x),0,0,&x);
    return result;
}

void verify_root(Wide total,Wide deficit,I e,I u,I x,I y,I z,Counts &n,I expected_t,I expected_w) {
    ++n.projections;
    mpz_class difference=big(total)*u-e;
    mpz_class dd=big(deficit);
    if(difference%dd!=0)std::abort();
    mpz_class product=difference/dd, sum=u-1, disc=sum*sum-4*product;
    if(disc<0 || !mpz_perfect_square_p(disc.get_mpz_t())) return;
    mpz_class root=sqrt(disc);
    if((sum-root)%2!=0)return;
    mpz_class t=(sum-root)/2,w=(sum+root)/2;
    if (t<=e || w<=t) return;
    ++n.hits;
    if (expected_t) {
        if (t!=expected_t || w!=expected_w) std::abort();
        return;
    }
    std::cerr << "integer completion x,y,z,t,w " << x << ' ' << y << ' ' << z
              << ' ' << t << ' ' << w << " excess " << e << '\n';
    std::exit(3);
}

void fractions(Wide total,Wide d,I e,I x,I y,I z,Counts &n,I expected_t=0,I expected_w=0) {
    if(2*Wide(e)*UMAX>=d)std::abort();
    Wide first=total,second=d;
    I q0=1,q1=0;
    bool positive=true;
    while(second!=0){
        Wide k=first/second;
        if(q1 && k>(UMAX-q0)/q1)break;
        I q2=q0+I(k)*q1;
        Wide r=first-k*second;
        if(positive && r && r<=e && e%I(r)==0){
            I f=e/I(r);
            if(q2<=UMAX/f && f*q2>2*e && (f*q2)%2)verify_root(total,d,e,f*q2,x,y,z,n,expected_t,expected_w);
        }
        first=second;second=r;q0=q1;q1=q2;positive=!positive;
        ++n.convergents;
    }
}

unsigned core_mask(I n) {
    return (n%5==0) | (unsigned(n%7==0)<<1) | (unsigned(n%11==0)<<2)
         | (unsigned(n%547==0)<<3) | (unsigned(n%1291==0)<<4);
}

int main(int argc,char**argv){
    // Two exact positive controls, including a nonprimitive rational with scaling factor 7.
    Wide ten20=Wide(10000000000ULL)*10000000000ULL;
    Counts examples;
    fractions(((ten20+8)*143+6)/25,ten20+8,6,0,0,0,examples,11,13);
    fractions(((ten20+2)*1435+7)/77,ten20+2,7,0,0,0,examples,35,41);
    if(examples.hits!=2)std::abort();
    if(argc==2 && std::string(argv[1])=="--controls"){std::cout<<"recovered (11,13) and (35,41)\n";return 0;}
    if(argc!=3){std::cerr<<"usage: verifier lower_x_offset upper_x_offset\n";return 1;}
    long lower_offset=std::stol(argv[1]), upper_offset=std::stol(argv[2]);
    if(lower_offset<0 || upper_offset<lower_offset || upper_offset>long(XHI-M)) return 1;
    I xlo=M+lower_offset, xhi=M+upper_offset;
    I yhi=std::min(YHI,2*xhi-M+4);
    I plow=xlo-(xlo%2==0);
    auto primes=odd_sieve(plow,yhi);
    I zlo=2*xlo-7; if(zlo%2==0)--zlo;
    I zhi=std::min(AHI+8,xhi+yhi+7);
    auto zpr=odd_sieve(zlo,zhi);
    std::vector<I> py;
    std::vector<unsigned> masks;
    for(I p=plow;p<=yhi;p+=2)if(primes[(p-plow)/2]){py.push_back(p);masks.push_back(core_mask(p+1));}
    std::array<int,36> ks{};
    for(int r=0;r<36;++r)for(int k:{-5,-3,-1})if((M+r+k)%36==6||(M+r+k)%36==30)ks[r]=k;
    Counts n;
    for(size_t i=0;i<py.size();++i) {
        I x=py[i];if(x<xlo)continue;if(x>xhi)break;
        I end=std::min({yhi,2*x-M+4,AHI+5-x});
        for(size_t j=i+1;j<py.size()&&py[j]<=end;++j){
            I y=py[j],sum=x+y;
            int k=ks[sum%36];if(!k)continue;
            I a=sum+k,e=M+a;if(e>=3*x||a>AHI)continue;
            ++n.xy;
            unsigned required=masks[i]|masks[j],allowed=core_mask(e);
            if(required&~allowed)continue;
            Wide two=2*Wide(M)*x*y,total0=Wide(S)*(x+1)*(y+1);
            for(int h:{-8,-4,-2,2}){
                I z=a-h;
                if(z<zlo||z>zhi||!zpr[(z-zlo)/2])continue;
                ++n.triples;
                if((core_mask(z+1)&~allowed) || (z+1)%x==0 || (z+1)%y==0)continue;
                ++n.local;
                Wide total=total0*(z+1),d=two*z-total;
                // Even E gives t>=E+1 and w>=E+3. Upper abundancy must exceed two.
                // At t0=E+1, the maximum w is [total*(E+2)-E]/[d*t0-total].
                // If the denominator is at least total, this is below E+2.
                Wide t0=e+1;
                if(d*t0<=total)std::abort();
                if(d*t0-total>=total)continue;
                ++n.rows;
                fractions(total,d,e,x,y,z,n);
            }
        }
    }
    std::cout<<"x "<<xlo<<".."<<xhi<<" xy "<<n.xy<<" triples after core mask "<<n.triples
             <<" local "<<n.local<<" fraction rows "<<n.rows<<" convergents "<<n.convergents
             <<" exact discriminants "<<n.projections<<"\n";
}
