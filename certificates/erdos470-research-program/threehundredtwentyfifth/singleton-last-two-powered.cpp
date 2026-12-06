// E=6, N=m^2 p^a q^b r, p<q<r, odd a,b>=3. Exact signed-height split.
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
Z big(W x){
    const U words[2]={U(x),U(x>>64)};
    Z r;mpz_import(r.get_mpz_t(),2,-1,sizeof(U),0,0,words);
    return r;
}
W gcdw(W a,W b){for(;b;){W t=a%b;a=b;b=t;}return a;}
struct Count{
 U cores=0,p_positive=0,p_negative=0,neg_first_heights=0,q_positions=0,wide=0,wide_q=0;
 U neg_pair=0,pos_pair=0,one_arm=0,arm_x=0,arm_y=0,terminal=0,gmp_caps=0,p_open=0,q_open=0,hits=0;
};
void finish(const Z& B2,const Z& S,U powered,U qlo,U m,U p,U q,U frozen_height,bool frozen_p,Count& n){
    if(S>=B2)return;
    Z g;mpz_gcd(g.get_mpz_t(),B2.get_mpz_t(),S.get_mpz_t());
    if(6%g!=0 || (powered>3 && S%powered==0))return;
    const Z A=(B2-S)*powered-B2,K=B2*(powered-1),F=6*Z(powered-1);
    if(A==0)return;
    const Z step=Z(powered)*powered;
    Z cap,R,k,U0;
    if(A<0)cap=(S-1)/(-A);
    else{
        R=2*((K-1)/(2*A));
        if(R<qlo+3)return;
        k=K-A*R;assert(k>0);
        U0=S*R+F;cap=U0/k;
    }
    U b=3;
    for(Z X=step*powered;X<=cap;X*=step,b+=2){
        ++n.terminal;
        const Z D=A*X+S;
        assert(D>0);
        Z r;
        if(A<0){
            Z num=K*X-F;
            if(num%D!=0)continue;
            r=num/D-1;
        }else{
            Z num=U0-k*X;
            if(num%D!=0)continue;
            r=R-num/D-1;
        }
        if(r<=qlo||mpz_even_p(r.get_mpz_t())||r%5==0||Z(m)%r==0)continue;
        ++n.hits;
        std::cout<<"HIT_OR_CONTROL "<<m<<' '<<p<<' '<<q<<' '<<(frozen_p?frozen_height:b)
                 <<' '<<(frozen_p?b:frozen_height)<<' '<<r<<'\n';
    }
}
int main(int argc,char**argv){
    const U limit=argc>1?std::stoull(argv[1]):10'000'000;
    assert(1<=limit&&limit<=MAX);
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
        U t=m;W s=1;
        while(t>1){
            U f=spf[t/2]?spf[t/2]:t;
            W x=1,g=1;
            do{t/=f;x*=f;g+=x;x*=f;g+=x;}while(t%f==0);
            s*=g;
        }
        const U M=m*m;
        const W M2=2*W(M);
        if(s>=M2||6%std::gcd(U(s),2*M))continue;
        ++n.cores;
        const W d=M2-s,z=M2/d;
        auto pgate=[&](U p){return s*p*(p+2)*(p+5)>M2*(p-1)*(p+1)*(p+4);};
        if(pgate(PT+1)){++n.p_open;std::cout<<"OPEN p_table "<<m<<'\n';}
        auto qrange=[&](U p,W lo,W hi,const char* tag,auto test){
            if(lo>hi)return;
            if(hi>QCAP){
                ++n.q_open;
                std::cout<<"OPEN "<<tag<<"_q "<<m<<' '<<p<<' '<<big(lo)<<' '<<big(hi)<<'\n';
            }else if(hi>PT){
                ++n.wide;
                const U prev=n.q_positions;
                for(U q=U(lo)|1;q<=hi;q+=2)test(q);
                n.wide_q+=n.q_positions-prev;
                std::cout<<"WIDE_DONE "<<tag<<' '<<m<<' '<<p<<' '<<(U(lo)|1)<<' '<<U(hi)<<' '<<n.q_positions-prev<<'\n';
            }else{
                for(auto it=std::lower_bound(primes.begin(),primes.end(),lo);it!=primes.end()&&*it<=hi;++it)test(*it);
            }
        };
        if(z>=3&&z<=PT&&z%2&&M2%d){
            U p=z;
            if(p!=5&&!comp[p/2]&&m%p&&(p==3||s%p)&&pgate(p)){
                ++n.p_negative;
                const W A=M2-d*p,step=W(p)*p,x0=step*p,cap=(s-1)/A;
                for(W X=x0,a=3;X<=cap;X*=step,a+=2){
                    ++n.neg_first_heights;
                    const W B2=M2*X,D=(s-A*X)/(p-1),S=B2-D;
                    assert(D>0);
                    if(6%gcdw(S,D)==0){
                        auto test=[&](U q){
                            if(q%5==0||m%q==0||S%q==0)return;
                            ++n.q_positions;
                            finish(big(B2),big(S),q,q,m,p,q,U(a),true,n);
                        };
                        qrange(p,std::max(W(p+2),S/D+1),(4*S+D-1)/(2*D),"negative",test);
                    }
                    if(X>cap/step)break;
                }
            }
        }
        for(auto it=std::lower_bound(primes.begin(),primes.end(),z+1);it!=primes.end();++it){
            const U p=*it;
            if(!pgate(p))break;
            if(m%p==0||(p>3&&s%p==0))continue;
            ++n.p_positive;
            const W A=d*p-M2,sp=s*p,x0=W(p)*p*p;
            assert(A>0);
            const W f=(s+x0-1)/x0;
            W lo=(sp-f)/(A+f)+1;
            if(sp<=TOP/x0&&A<=(TOP-s)/x0)lo=(sp*x0-s)/(A*x0+s)+1;
            auto test=[&](U q){
                if(q%5==0||m%q==0||s%q==0)return;
                ++n.q_positions;
                const W alpha=W(p-1)*(q-1),K=M2*alpha,L=s*p*q,x0=W(p)*p*p,y0=W(q)*q*q;
                if(K==L)return;  // q>p fresh prime cannot divide 2m^2(p-1)
                auto arm=[&](bool freeze_p,const Z& cap){
                    U u=freeze_p?p:q,v=freeze_p?q:p,a=3;
                    const Z step=Z(u)*u,start=step*u;
                    for(Z X=start;X<=cap;X*=step,a+=2){
                        if(freeze_p)++n.arm_x;else ++n.arm_y;
                        const Z B2=big(M2)*X,S=big(s)*(u*X-1)/(u-1);
                        finish(B2,S,v,q,m,p,q,a,freeze_p,n);
                    }
                };
                if(K<L){
                    ++n.neg_pair;
                    const W G=L-K,Xcap=(2*s*q-1)/G,Ycap=(2*s*p-1)/G;
                    if(Xcap>=x0)arm(true,big(Xcap));
                    if(Ycap>=y0)arm(false,big(Ycap));
                    return;
                }
                ++n.pos_pair;
                const W G=K-L,R=2*((K-1)/(2*G));
                if(R<W(q)+3)return;
                const W k=K-G*R;
                const W w=R<=(6*alpha)/s?6*alpha-R*s:0;
                // Round the small remainder up, preserving both geometric branches.
                const W shift=2*((w+y0-1)/y0);
                const W xx=2*s*q,yy=2*s*p;
                if(R<=(TOP-shift)/xx && R<=TOP/yy){
                    const W ax=xx*R/2,ay=yy*R/2;
                    auto ceil=[](W a,W b){return a/b+(a%b!=0);};
                    const W bx=ceil(ay,y0),by=ceil(ax,x0);
                    const bool singleX=k>bx,singleY=k>by;
                    const W wx=ceil(w,y0),wy=ceil(w,x0);
                    if((singleX && wx<=TOP-ax) && (singleY && wy<=TOP-ay)){
                        const W xc=(ax+wx)/(k-bx),yc=(ay+wy)/(k-by);
                        ++n.one_arm;
                        if(xc<x0||yc<y0)return;
                        if(xc/x0<=yc/y0)arm(true,big(xc));else arm(false,big(yc));
                        return;
                    }else if(singleX&&wx<=TOP-ax){
                        const W xc=(ax+wx)/(k-bx);
                        ++n.one_arm;
                        if(xc>=x0)arm(true,big(xc));
                        return;
                    }else if(singleY&&wy<=TOP-ay){
                        const W yc=(ay+wy)/(k-by);
                        ++n.one_arm;
                        if(yc>=y0)arm(false,big(yc));
                        return;
                    }
                    const W Xcap=(xx*R+shift)/k,Ycap=yy*R/k;
                    if(Xcap>=x0)arm(true,big(Xcap));
                    if(Ycap>=y0)arm(false,big(Ycap));
                }else{
                    ++n.gmp_caps;
                    const Z zR=big(R),zk=big(k),Xcap=(big(xx)*zR+big(shift))/zk,Ycap=big(yy)*zR/zk;
                    if(Xcap>=big(x0))arm(true,Xcap);
                    if(Ycap>=big(y0))arm(false,Ycap);
                }
            };
            qrange(p,std::max(W(p+2),lo),(4*sp+A-1)/(2*A),"positive",test);
        }
    }
    std::cout<<"SUMMARY "<<limit<<" cores="<<n.cores<<" p_positive="<<n.p_positive<<" p_negative="<<n.p_negative
             <<" negative_first_heights="<<n.neg_first_heights<<" q_positions="<<n.q_positions<<" wide_windows="<<n.wide
             <<" wide_q="<<n.wide_q<<" negative_pair="<<n.neg_pair<<" positive_pair="<<n.pos_pair
             <<" one_arm="<<n.one_arm<<" freeze_x="<<n.arm_x<<" freeze_y="<<n.arm_y<<" terminal_heights="<<n.terminal<<" gmp_caps="<<n.gmp_caps
             <<" p_open="<<n.p_open<<" q_open="<<n.q_open<<" hits_or_controls="<<n.hits<<'\n';
    return n.p_open||n.q_open||n.hits;
}
