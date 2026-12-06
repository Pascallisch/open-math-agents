// E6, odd a>=3: N=m^2 p^a q r with p<q<r. Exact arithmetic everywhere.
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
    const U w[2]={U(x),U(x>>64)};
    Z r;mpz_import(r.get_mpz_t(),2,-1,sizeof(U),0,0,w);
    return r;
}
W gcdw(W a,W b){for(;b;){W t=a%b;a=b;b=t;}return a;}
struct Count {
    U cores=0,negative_p=0,positive_p=0,negative_heights=0,qs=0,wide=0,wide_q=0;
    U geometric=0,gmp=0,hits=0,p_open=0,q_open=0;
};
int main(int argc,char**argv){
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
        W s=1;
        while(t>1){
            const U u=spf[t/2]?spf[t/2]:t;
            W g=1,f=1;
            do{t/=u;f*=u;g+=f;f*=u;g+=f;}while(t%u==0);
            s*=g;
        }
        const U M=m*m;
        const W M2=2*W(M);
        if(s>=M2||6%std::gcd(U(s),2*M))continue;
        ++n.cores;
        const W d=M2-s,z=M2/d;
        auto pgate=[&](U p){return s*p*(p+3)*(p+5)>M2*(p-1)*(p+2)*(p+4);};
        if(pgate(PT+1)){++n.p_open;std::cout<<"OPEN p_table "<<m<<'\n';}
        auto emit=[&](U p,U q,U a,const Z& r){
            if(r<=q || !mpz_odd_p(r.get_mpz_t()) || r%5==0 || Z(m)%r==0)return;
            ++n.hits;
            std::cout<<"HIT_OR_CONTROL "<<m<<' '<<p<<' '<<q<<' '<<r<<' '<<a<<'\n';
        };
        auto rangeq=[&](U p,W lo,W hi,const char* type,auto test){
            if(lo>hi)return;
            if(hi>QCAP){
                ++n.q_open;
                std::cout<<"OPEN "<<type<<"_q "<<m<<' '<<p<<' '<<big(lo)<<' '<<big(hi)<<'\n';
                return;
            }
            if(hi>PT){
                ++n.wide;
                const U prev=n.qs;
                for(U q=U(lo)|1;q<=hi;q+=2)test(q);
                n.wide_q+=n.qs-prev;
                std::cout<<"WIDE_DONE "<<type<<' '<<m<<' '<<p<<' '<<(U(lo)|1)<<' '<<U(hi)<<' '<<n.qs-prev<<'\n';
            }else{
                for(auto it=std::lower_bound(primes.begin(),primes.end(),lo);
                    it!=primes.end()&&*it<=hi;++it)test(*it);
            }
        };
        if(z>=3&&z<=PT&&z%2&&M2%d){
            U p=z;
            if(p!=5&&!comp[p/2]&&m%p&&(p==3||s%p)&&pgate(p)){
                ++n.negative_p;
                const W A=M2-d*p,x0=W(p)*p*p,step=W(p)*p,cap=(s-1)/A;
                for(W X=x0,a=3;X<=cap;X*=step,a+=2){
                    ++n.negative_heights;
                    // Compute the divisor sum from the deficiency, without forming s*p*X.
                    assert((s-A*X)%(p-1)==0);
                    const W D=(s-A*X)/(p-1),S=M2*X-D;
                    assert(D>0&&S>0);
                    if(6%gcdw(S,D)==0){
                        auto test=[&](U q){
                            if(m%q==0||q%5==0||S%q==0)return;
                            ++n.qs;
                            const W den=D*q-S;
                            assert(den>0);
                            if(S<=TOP/(q+1)){
                                W T=S*(q+1)-6;
                                if(T%den==0)emit(p,q,U(a),big(T/den));
                            }else{
                                ++n.gmp;
                                const Z T=big(S)*(q+1)-6,zD=big(den);
                                if(T%zD==0)emit(p,q,U(a),T/zD);
                            }
                        };
                        // Avoid 128-bit products of a large deficiency and the guard cap.
                        rangeq(p,std::max(W(p+2),S/D+1),(2*S-1)/D,"negative",test);
                    }
                    if(X>cap/step)break;
                }
            }
        }
        for(auto pi=std::lower_bound(primes.begin(),primes.end(),z+1);pi!=primes.end();++pi){
            const U p=*pi;
            if(!pgate(p))break;
            if(m%p==0||(p>3&&s%p==0))continue;
            ++n.positive_p;
            const W A=d*p-M2,x0=W(p)*p*p,step=W(p)*p,sp=s*p,F=6*W(p-1);
            assert(A>0&&A<2*s);
            const W k0=(s+x0-1)/x0;
            W lo=(sp-k0)/(A+k0)+1; // conservative integer lower bound on the first pole
            if(sp<=TOP/x0 && A<=(TOP-s)/x0)lo=(sp*x0-s)/(A*x0+s)+1;
            auto test=[&](U q){
                if(m%q==0||q%5==0||s%q==0)return;
                ++n.qs;
                const W C=s*(q+1),K=p*C;
                if(A*q==sp)return; // q|s, impossible at E=6
                if(A*q<sp){
                    const W H=sp-A*q,cap=(C-1)/H;
                    for(W X=x0,a=3;X<=cap;X*=step,a+=2){
                        ++n.geometric;
                        const W den=C-H*X;
                        if(K<=TOP/X){
                            const W T=K*X-C-F;
                            if(T%den==0)emit(p,q,U(a),big(T/den));
                        }else{
                            ++n.gmp;
                            const Z T=big(K)*big(X)-big(C)-big(F),zD=big(den);
                            if(T%zD==0)emit(p,q,U(a),T/zD);
                        }
                        if(X>cap/step)break;
                    }
                    return;
                }
                const W J=A*q-sp;
                assert(K>J);
                const W R=2*((K-1-J)/(2*J))+1;
                if(R<=q)return;
                const W k=K-J*R;
                assert(k>0);
                if(C>(TOP-F)/(R+1)){
                    ++n.gmp;
                    const Z zC=big(C),zJ=big(J),zR=big(R),zk=big(k),U0=zC*(zR+1)+big(F),cap=U0/zk;
                    const Z zs=big(step);
                    for(Z X=big(x0);X<=cap;X*=zs){
                        ++n.geometric;
                        const Z D=zJ*X+zC,T=U0-zk*X;
                        if(T%D==0){
                            U a=0;Z y=X;
                            while(y>1){assert(y%p==0);y/=p;++a;}
                            emit(p,q,a,zR-T/D);
                        }
                    }
                    return;
                }
                const W U0=C*(R+1)+F,cap=U0/k;
                for(W X=x0,a=3;X<=cap;X*=step,a+=2){
                    ++n.geometric;
                    const W T=U0-k*X;
                    if(T==0)emit(p,q,U(a),big(R));
                    else if(T/2>=C&&X<=(T/2-C)/J){
                        const W den=J*X+C;
                        if(T%den==0&&R>T/den)emit(p,q,U(a),big(R-T/den));
                    }
                    if(X>cap/step)break;
                }
            };
            rangeq(p,std::max(W(p+2),lo),(2*sp-1)/A,"positive",test);
        }
    }
    std::cout<<"SUMMARY "<<limit<<" cores="<<n.cores<<" negative_p="<<n.negative_p<<" positive_p="<<n.positive_p
             <<" negative_heights="<<n.negative_heights<<" qtests="<<n.qs<<" wide_windows="<<n.wide
             <<" wide_q="<<n.wide_q<<" geometric="<<n.geometric<<" gmp="<<n.gmp
             <<" p_open="<<n.p_open<<" q_open="<<n.q_open<<" hits_or_controls="<<n.hits<<'\n';
    return n.p_open||n.q_open||n.hits;
}
