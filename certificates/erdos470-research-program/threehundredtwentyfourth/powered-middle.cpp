// E6, odd a>=3: N=m^2 p q^a r with p<q<r. Exact arithmetic everywhere.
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
    U cores=0,first=0,good=0,neg_q=0,pos_q=0,wide=0,wide_q=0,geometric=0,gmp=0,hits=0,p_open=0,q_open=0;
};
int main(int argc,char**argv){
    U limit=argc>1?std::stoull(argv[1]):10'000'000;
    assert(limit>0 && limit<=MAX);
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
        auto pgate=[&](U p){return s0*(p+2)*(p+5)>2*W(M)*p*(p+4);};
        if(pgate(PT+1)){++n.p_open;std::cout<<"OPEN p_table "<<m<<'\n';}
        for(U p:primes){
            if(!pgate(p))break;
            if(m%p==0)continue;
            ++n.first;
            const W B2=2*W(M)*p,S=s0*(p+1);
            if(B2<=S||6%gcdw(B2,S))continue;
            const W d=B2-S;
            ++n.good;
            auto qgate=[&](U q){return d*(q-1)*(q+2)<2*S*(q+1);};
            auto test=[&](U q){
                assert(q>p&&q%2);
                if(q%5==0||m%q==0||S%q==0||!qgate(q))return;
                const W dq=d*q,K=B2*(q-1),F=6*W(q-1),u0=W(q)*q*q,step=W(q)*q;
                if(dq==B2)return; // saturation equality impossible by freshness
                auto emit=[&](U a,const Z& r1) {
                    if(r1<=q+1||mpz_odd_p(r1.get_mpz_t()))return;
                    Z r=r1-1;
                    if(r%5==0||Z(m)%r==0)return;
                    ++n.hits;
                    std::cout<<"HIT_OR_CONTROL "<<m<<' '<<p<<' '<<q<<' '<<r<<' '<<a<<'\n';
                };
                if(dq<B2){
                    ++n.neg_q;
                    const W A=B2-dq,cap=(S-1)/A;
                    for(W X=u0, a=3;X<=cap;X*=step,a+=2){
                        ++n.geometric;
                        const W den=S-A*X;
                        if(K<=TOP/X){
                            const W z=K*X-F;
                            if(z%den==0)emit(U(a),big(z/den));
                        }else{
                            ++n.gmp;
                            const Z z=big(K)*big(X)-big(F),b=big(den);
                            if(z%b==0)emit(U(a),z/b);
                        }
                        if(X>cap/step)break;
                    }
                    return;
                }
                ++n.pos_q;
                const W A=dq-B2,R=2*((K-1)/(2*A));
                if(R<W(q)+3)return;
                const W k=K-A*R;
                assert(k>0);
                if(S>(TOP-F)/R){
                    ++n.gmp;
                    const Z zS=big(S),zA=big(A),zR=big(R),zk=big(k),U0=zS*zR+big(F),cap=U0/zk;
                    const Z zs=big(step);
                    for(Z X=big(u0);X<=cap;X*=zs){
                        ++n.geometric;
                        const Z D=zA*X+zS,T=U0-zk*X;
                        if(T%D==0){
                            U a=0;Z y=X;
                            while(y>1){assert(y%q==0);y/=q;++a;}
                            emit(a,zR-T/D);
                        }
                    }
                    return;
                }
                const W U0=S*R+F,cap=U0/k;
                for(W X=u0,a=3;X<=cap;X*=step,a+=2){
                    ++n.geometric;
                    const W T=U0-k*X;
                    if(T==0)emit(U(a),big(R));
                    else if(T>=S&&X<=(T-S)/A){
                        const W den=A*X+S;
                        assert(den>0);
                        if(T%den==0&&R>T/den)emit(U(a),big(R-T/den));
                    }
                    if(X>cap/step)break;
                }
            };
            // On the negative-saturation side q is within strictly less than one of 2B/d.
            const W z=B2/d;
            if(B2%d && z>p && z%2 && (B2-d*z)<=(S-1)/27){
                if(z<=QCAP)test(U(z));else{++n.q_open;std::cout<<"OPEN negative_q "<<m<<' '<<p<<'\n';}
            }
            const W lo=std::max(W(p+2),z+1),hi=(4*S+d-1)/(2*d);
            if(lo>hi)continue;
            if(hi>QCAP){
                ++n.q_open;
                std::cout<<"OPEN positive_q "<<m<<' '<<p<<'\n';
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
             <<" negative_q="<<n.neg_q<<" positive_q="<<n.pos_q<<" wide_windows="<<n.wide
             <<" wide_q="<<n.wide_q<<" geometric="<<n.geometric<<" gmp="<<n.gmp
             <<" p_open="<<n.p_open<<" q_open="<<n.q_open<<" hits_or_controls="<<n.hits<<'\n';
    return n.p_open||n.q_open||n.hits;
}
