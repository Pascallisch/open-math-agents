// E=6, N=m^2 p q^b r^a, p<q<r, odd a,b>=3. No fixed height cap.
#include <algorithm>
#include <cassert>
#include <cstdint>
#include <gmpxx.h>
#include <iostream>
#include <numeric>
#include <string>
#include <vector>
using U=uint64_t;using W=__uint128_t;using Z=mpz_class;
constexpr U PT=20'000'000,QCAP=1'000'000'000,MAX=100'000'000;
constexpr W TOP=~W(0);
Z big(W x) {
    const U words[2]={U(x),U(x>>64)};
    Z r;mpz_import(r.get_mpz_t(),2,-1,sizeof(U),0,0,words);
    return r;
}
W gcdw(W a,W b){for(;b;){W t=a%b;a=b;b=t;}return a;}
struct Count {
    U cores=0,first=0,good=0,neg_q=0,pos_q=0,wide=0,wide_q=0,interior=0,end_menus=0,end_geometric=0,gmp=0;
    U p_open=0,q_open=0,hits=0;
};
int main(int argc,char** argv){
    U limit=argc>1?std::stoull(argv[1]):10'000'000;
    assert(limit>0&&limit<=MAX);
    std::vector<uint32_t> spf(limit/2+1);
    for(U p=3;p*p<=limit;p+=2)if(!spf[p/2])
        for(U t=p*p;t<=limit;t+=2*p)if(!spf[t/2])spf[t/2]=p;
    std::vector<bool> comp(PT/2+1);
    for(U p=3;p*p<=PT;p+=2)if(!comp[p/2])
        for(U t=p*p;t<=PT;t+=2*p)comp[t/2]=true;
    std::vector<uint32_t> primes;
    for(U p=3;p<=PT;p+=2)if(p!=5&&!comp[p/2])primes.push_back(p);
    Count n;
    for(U m=1;m<=limit;m+=2){
        if(m%5==0)continue;
        U t=m;
        W s0=1;
        while(t>1){
            const U u=spf[t/2]?spf[t/2]:t;
            W g=1,f=1;
            do{t/=u;f*=u;g+=f;f*=u;g+=f;}while(t%u==0);
            s0*=g;
        }
        const U M=m*m;
        if(s0>=2*W(M)||6%std::gcd(U(s0),2*M))continue;
        ++n.cores;
        auto pgate=[&](U p){return s0*(p+2)*(p+4)>2*W(M)*p*(p+3);};
        if(pgate(PT+1)){++n.p_open;std::cout<<"OPEN p_table "<<m<<'\n';}
        for(U p:primes){
            if(!pgate(p))break;
            if(m%p==0)continue;
            ++n.first;
            const W B2=2*W(M)*p,S=s0*(p+1);
            if(B2<=S||6%gcdw(B2,S))continue;
            ++n.good;
            const W d=B2-S;
            auto qgate=[&](U q){return d*(W(q)*q-1)<S*(2*q+1);};
            auto test=[&](U q){
                assert(q>p&&q%2);
                if(q%5==0||m%q==0||S%q==0||!qgate(q))return;
                const W dq=d*q,K=B2*(q-1),C=S+6*W(q-1),u0=W(q)*q*q,step=W(q)*q;
                if(dq==B2)return;   // Fresh prime q cannot divide 2B.
                auto digitbig=[&](U b,const Z& rr,Z y){
                    if(rr<=q||mpz_even_p(rr.get_mpz_t())||rr%5==0||Z(m)%rr==0)return;
                    U a=0;
                    while(y>0&&y%rr==1){++a;y/=rr;}
                    if(y==0&&a>=3&&(a&1)){
                        ++n.hits;
                        std::cout<<"HIT_OR_CONTROL "<<m<<' '<<p<<' '<<q<<' '<<b<<' '<<rr<<' '<<a<<'\n';
                    }
                };
                auto digit=[&](U b,W rr,W y){
                    if(rr<=q||!(rr&1)||rr%5==0||W(m)%rr==0)return;
                    U a=0;
                    while(y>0&&y%rr==1){++a;y/=rr;}
                    if(y==0&&a>=3&&(a&1)){
                        ++n.hits;
                        std::cout<<"HIT_OR_CONTROL "<<m<<' '<<p<<' '<<q<<' '<<b<<' '<<big(rr)<<' '<<a<<'\n';
                    }
                };
                auto trybig=[&](U b,const Z& X,const Z& dn,const Z* less){
                    ++n.gmp;
                    assert(dn%U(q-1)==0);
                    const Z D=dn/(q-1),v=big(B2)*X;
                    assert(D>0);
                    const Z rr=v/D,j=v%D;
                    if(j==0||(less&&rr>=*less))return;
                    const Z t=D+6;
                    if(t%j==0)digitbig(b,rr,t/j);
                };
                auto trynative=[&](U b,W X,W dn,W less){
                    assert(dn%(q-1)==0);
                    if(B2>TOP/X){
                        Z zl=big(less);
                        trybig(b,big(X),big(dn),less?&zl:nullptr);
                        return;
                    }
                    const W D=dn/(q-1),v=B2*X;
                    assert(D>0);
                    const W rr=v/D,j=v%D;
                    if(j==0||(less&&rr>=less))return;
                    if((D+6)%j==0)digit(b,rr,(D+6)/j);
                };
                if(dq<B2){
                    ++n.neg_q;
                    const W h=B2-dq,cap=(S-1)/h;
                    for(W X=u0,b=3;X<=cap;X*=step,b+=2){
                        ++n.interior;
                        trynative(U(b),X,S-h*X,0);
                        if(X>cap/step)break;
                    }
                    return;
                }
                ++n.pos_q;
                const W A=dq-B2;
                if(K<=A)return;
                const W R=2*((K-1-A)/(2*A))+1;
                if(R<W(q)+2)return;
                const W J=K-A*R;
                assert(J>0&&J<=2*A);
                // First all r<=R-2. Since P>=13, X <= (13SR+C)/(13J+25A).
                const W den=13*J+25*A;
                if(S<=((TOP-C)/13)/R){
                    const W SR=S*R,cap=(13*SR+C)/den;
                    for(W X=u0,b=3;X<=cap;X*=step,b+=2){
                        ++n.interior;
                        if(A<=(TOP-S)/X)trynative(U(b),X,A*X+S,R);
                        else{Z zR=big(R);trybig(U(b),big(X),big(A)*big(X)+big(S),&zR);}
                        if(X>cap/step)break;
                    }
                }else{
                    ++n.gmp;
                    const Z zR=big(R),zA=big(A),zS=big(S),cap=(13*zS*zR+big(C))/big(den),zs=big(step);
                    U b=3;
                    for(Z X=big(u0);X<=cap;X*=zs,b+=2){++n.interior;trybig(b,X,zA*X+zS,&zR);}
                }
                // Exceptional largest odd base. Only unconditional compositeness filters.
                if(R%5==0||W(m)%R==0||S%R==0||(R<=PT&&comp[U(R)/2]))return;
                for(U l:{3,7,11,13,17,19,23,29,31,37})if(R>l&&R%l==0)return;
                // Cheap coarse cap: if P3>=ceil(2A/J), then X<=(2SR+2C/13)/J.
                // P3>=R^2; compare without a potentially overflowing square.
                const W cut=(2*A+J-1)/J;
                if(R>(cut-1)/R && S<=(TOP-2*(C/13)-2)/(2*R)){
                    if(u0>(2*(S*R)+2*(C/13)+2)/J)return;
                }
                ++n.end_menus;
                const Z zR=big(R),zJ=big(J),zA=big(A),SR=big(S)*zR,zC=big(C);
                const Z square=zR*zR;
                Z P=square+zR+1;
                while(zJ*P<=zA)P=P*square+zR+1;
                const Z cap=(SR*P+zC)/(zJ*P-zA),zs=big(step);
                U b=3;
                for(Z X=big(u0);X<=cap;X*=zs,b+=2){
                    ++n.end_geometric;
                    const Z left=zJ*X-SR,right=zA*X+zC;
                    if(left>0&&right%left==0)digitbig(b,zR,right/left);
                }
            };
            const W z=B2/d;
            if(B2%d&&z>p&&z%2&&(B2-d*z)<=(S-1)/27){
                if(z<=QCAP)test(U(z));else{++n.q_open;std::cout<<"OPEN negative_q "<<m<<' '<<p<<'\n';}
            }
            const W lo=std::max(W(p+2),z+1),hi=(2*S+d-1)/d;
            if(lo>hi)continue;
            if(hi>QCAP){
                ++n.q_open;
                std::cout<<"OPEN positive_q "<<m<<' '<<p<<' '<<big(hi)<<'\n';
                continue;
            }
            if(hi>PT){
                ++n.wide;
                const U prev=n.pos_q;
                for(U q=U(lo)|1;q<=hi;q+=2)test(q);
                n.wide_q+=n.pos_q-prev;
                std::cout<<"WIDE_DONE "<<m<<' '<<p<<' '<<(U(lo)|1)<<' '<<U(hi)<<' '<<n.pos_q-prev<<'\n';
            }else{
                for(auto it=std::lower_bound(primes.begin(),primes.end(),lo);
                    it!=primes.end()&&*it<=hi;++it)test(*it);
            }
        }
    }
    std::cout<<"SUMMARY "<<limit<<" cores="<<n.cores<<" first="<<n.first<<" good="<<n.good
             <<" negative_q="<<n.neg_q<<" positive_q="<<n.pos_q<<" wide_windows="<<n.wide<<" wide_q="<<n.wide_q
             <<" interior="<<n.interior<<" endpoint_menus="<<n.end_menus<<" endpoint_geometric="<<n.end_geometric
             <<" gmp="<<n.gmp<<" p_open="<<n.p_open<<" q_open="<<n.q_open<<" hits_or_controls="<<n.hits<<'\n';
    return n.p_open||n.q_open||n.hits;
}
