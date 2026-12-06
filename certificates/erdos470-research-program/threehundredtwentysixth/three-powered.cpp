// E=6, N=m^2 p^a q^b r^c, p<q<r, odd a,b,c>=3. No fixed height cap.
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
    U p_open=0,q_open=0,hits=0,neg_first=0,negative_heights=0,outer_q=0;
    U outer_negative=0,outer_interior=0,outer_endpoint=0,freeze_x=0,freeze_y=0,big_core=0,cap_gmp=0;
};
void fixed_pair(U m,U minimum,U q,U frozen,U frozen_a,W B2,W S,const std::vector<bool>& comp,Count& n){
    assert(B2>S && minimum>=q && q>2);
    const W d=B2-S;
                const W dq=d*q,K=B2*(q-1),C=S+6*W(q-1),u0=W(q)*q*q,step=W(q)*q;
                if(dq==B2)return;   // Fresh prime q cannot divide 2B.
                auto digitbig=[&](U b,const Z& rr,Z y){
                    if(rr<=minimum||mpz_even_p(rr.get_mpz_t())||rr%5==0||Z(m)%rr==0)return;
                    U a=0;
                    while(y>0&&y%rr==1){++a;y/=rr;}
                    if(y==0&&a>=3&&(a&1)){
                        ++n.hits;
                        std::cout<<"HIT_OR_CONTROL "<<m<<' '<<frozen<<' '<<frozen_a<<' '<<q<<' '<<b<<' '<<rr<<' '<<a<<'\n';
                    }
                };
                auto digit=[&](U b,W rr,W y){
                    if(rr<=minimum||!(rr&1)||rr%5==0||W(m)%rr==0)return;
                    U a=0;
                    while(y>0&&y%rr==1){++a;y/=rr;}
                    if(y==0&&a>=3&&(a&1)){
                        ++n.hits;
                        std::cout<<"HIT_OR_CONTROL "<<m<<' '<<frozen<<' '<<frozen_a<<' '<<q<<' '<<b<<' '<<big(rr)<<' '<<a<<'\n';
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
                if(R<W(minimum)+2)return;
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
}

// A frozen core can be wider than the fast path, even when m itself is bounded.
void fixed_pair_big(U m,U minimum,U q,U frozen,U frozen_a,const Z& B2,const Z& S,Count& n){
    ++n.big_core;
    assert(B2>S&&S>0&&q<=minimum);
    const Z A=(B2-S)*q-B2,K=B2*(q-1),C=S+6*Z(q-1);
    if(A==0)return;
    const Z step=Z(q)*q,start=step*q;
    auto digit=[&](U b,const Z& r,Z P){
        if(r<=minimum||mpz_even_p(r.get_mpz_t())||r%5==0||Z(m)%r==0)return;
        U a=0;while(P>0&&P%r==1){++a;P/=r;}
        if(P==0&&a>=3&&(a&1)){
            ++n.hits;
            std::cout<<"HIT_OR_CONTROL "<<m<<' '<<frozen<<' '<<frozen_a<<' '<<q<<' '<<b<<' '<<r<<' '<<a<<'\n';
        }
    };
    auto interior=[&](const Z& cap,const Z* upper){
        U b=3;
        for(Z X=start;X<=cap;X*=step,b+=2){
            ++n.interior;
            const Z num=A*X+S,D=num/(q-1),Y=B2*X;
            assert(D>0&&num%(q-1)==0);
            const Z r=Y/D,j=Y%D;
            if(j==0||(upper&&r>=*upper)||(D+6)%j!=0)continue;
            digit(b,r,(D+6)/j);
        }
    };
    if(A<0){++n.neg_q;interior((S-1)/(-A),nullptr);return;}
    ++n.pos_q;
    if(K<=A)return;
    const Z R=2*((K-1-A)/(2*A))+1;
    if(R<minimum+2)return;
    const Z J=K-A*R,SR=S*R;
    assert(J>0);
    interior((13*SR+C)/(13*J+25*A),&R);
    if(R%5==0||Z(m)%R==0||S%R==0)return;
    for(U f:{3,7,11,13,17,19,23,29,31,37})if(R>f&&R%f==0)return;
    ++n.end_menus;
    const Z R2=R*R;
    Z P=R2+R+1;
    while(J*P<=A)P=P*R2+R+1;
    const Z cap=(SR*P+C)/(J*P-A);
    U b=3;
    for(Z X=start;X<=cap;X*=step,b+=2){
        ++n.end_geometric;
        const Z left=J*X-SR,right=A*X+C;
        if(left>0&&right%left==0)digit(b,R,right/left);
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
            W v=1,g=1;
            do{t/=f;v*=f;g+=v;v*=f;g+=v;}while(t%f==0);
            s*=g;
        }
        const U M=m*m;
        const W M2=2*W(M);
        if(s>=M2||6%std::gcd(U(s),2*M))continue;
        ++n.cores;
        const W d=M2-s,z=M2/d;
        auto pgate=[&](U p){return s*p*(p+2)*(p+4)>M2*(p-1)*(p+1)*(p+3);};
        if(pgate(PT+1)){++n.p_open;std::cout<<"OPEN p_table "<<m<<'\n';}
        auto qrange=[&](U p,W lo,W hi,const char* tag,auto test){
            if(lo>hi)return;
            if(hi>QCAP){
                ++n.q_open;
                std::cout<<"OPEN "<<tag<<"_q "<<m<<' '<<p<<' '<<big(lo)<<' '<<big(hi)<<'\n';
            }else if(hi>PT){
                ++n.wide;
                const U prev=n.outer_q;
                for(U q=U(lo)|1;q<=hi;q+=2)test(q);
                n.wide_q+=n.outer_q-prev;
                std::cout<<"WIDE_DONE "<<tag<<' '<<m<<' '<<p<<' '<<(U(lo)|1)<<' '<<U(hi)<<' '<<n.outer_q-prev<<'\n';
            }else{
                for(auto it=std::lower_bound(primes.begin(),primes.end(),lo);
                    it!=primes.end()&&*it<=hi;++it)test(*it);
            }
        };
        auto call=[&](U frozen,U a,U powered,U minimum,W B2,W S){
            if(S>=B2||6%gcdw(S,B2)||(powered>3&&S%powered==0))return;
            if(B2<=TOP/(100*W(powered)))fixed_pair(m,minimum,powered,frozen,a,B2,S,comp,n);
            else fixed_pair_big(m,minimum,powered,frozen,a,big(B2),big(S),n);
        };
        if(z>=3&&z<=PT&&z%2&&M2%d){
            U p=z;
            if(p!=5&&!comp[p/2]&&m%p&&(p==3||s%p)&&pgate(p)){
                ++n.neg_first;
                const W A=M2-d*p,step=W(p)*p,x0=step*p,cap=(s-1)/A;
                for(W X=x0,a=3;X<=cap;X*=step,a+=2){
                    ++n.negative_heights;
                    assert((s-A*X)%(p-1)==0);
                    const W B2=M2*X,D=(s-A*X)/(p-1),S=B2-D;
                    assert(D>0&&S>0);
                    if(6%gcdw(S,D)==0){
                        auto test=[&](U q){
                            if(q%5==0||m%q==0||S%q==0)return;
                            ++n.outer_q;
                            call(p,U(a),q,q,B2,S);
                        };
                        qrange(p,std::max(W(p+2),S/D+1),(2*S+D-1)/D,"negative",test);
                    }
                    if(X>cap/step)break;
                }
            }
        }
        for(auto it=std::lower_bound(primes.begin(),primes.end(),z+1);it!=primes.end();++it){
            const U p=*it;
            if(!pgate(p))break;
            if(m%p==0||(p>3&&s%p==0))continue;
            ++n.first;
            const W A=d*p-M2,sp=s*p,x0=W(p)*p*p;
            assert(A>0);
            const W f=(s+x0-1)/x0;
            W lo=(sp-f)/(A+f)+1;
            if(sp<=TOP/x0&&A<=(TOP-s)/x0)lo=(sp*x0-s)/(A*x0+s)+1;
            auto test=[&](U q){
                if(q%5==0||m%q==0||s%q==0)return;
                ++n.outer_q;
                const W alpha=W(p-1)*(q-1),K=M2*alpha,L=sp*q,y0=W(q)*q*q,w0=6*alpha;
                if(K==L)return; // impossible for prime q>p fresh to m
                auto arm=[&](bool freeze_p,W cap){
                    const U u=freeze_p?p:q,v=freeze_p?q:p;
                    const W step=W(u)*u;
                    for(W X=step*u,a=3;X<=cap;X*=step,a+=2){
                        if(freeze_p)++n.freeze_x;else ++n.freeze_y;
                        if(X<=TOP/M2){
                            const W B2=M2*X,rep=X+(X-1)/(u-1);
                            if(rep<=TOP/s)call(u,U(a),v,q,B2,s*rep);
                        }else{
                            const Z B2=big(M2)*big(X),S=big(s)*(big(X)+(big(X)-1)/(u-1));
                            Z g;mpz_gcd(g.get_mpz_t(),B2.get_mpz_t(),S.get_mpz_t());
                            if(S<B2&&6%g==0&&(v==3||S%v!=0))fixed_pair_big(m,q,v,u,U(a),B2,S,n);
                        }
                        if(X>cap/step)break;
                    }
                };
                auto arm_big=[&](bool freeze_p,const Z& cap){
                    if(cap<=big(TOP)){
                        if(cap<0)return;
                        U words[2]={0,0};size_t nwords=0;
                        mpz_export(words,&nwords,-1,sizeof(U),0,0,cap.get_mpz_t());
                        assert(nwords<=2);
                        arm(freeze_p,W(words[1])<<64|words[0]);
                        return;
                    }
                    const U u=freeze_p?p:q,v=freeze_p?q:p;
                    const Z step=Z(u)*u;
                    U a=3;
                    for(Z X=step*u;X<=cap;X*=step,a+=2){
                        if(freeze_p)++n.freeze_x;else ++n.freeze_y;
                        const Z B2=big(M2)*X,S=big(s)*(X+(X-1)/(u-1));
                        Z g;mpz_gcd(g.get_mpz_t(),B2.get_mpz_t(),S.get_mpz_t());
                        if(S<B2&&6%g==0&&(v==3||S%v!=0))fixed_pair_big(m,q,v,u,a,B2,S,n);
                    }
                };
                if(K<L){
                    ++n.outer_negative;
                    const W G=L-K,xc=(2*s*q-1)/G,yc=(2*sp-1)/G;
                    if(xc>=x0)arm(true,xc);
                    if(yc>=y0)arm(false,yc);
                    return;
                }
                const W G=K-L;
                if(K<=G)return;
                const W R=2*((K-1-G)/(2*G))+1;
                if(R<W(q)+2)return;
                const W k=K-G*R;
                assert(k>0&&k<=2*G);
                // h*X*Y <= f*s*p*X + f*s*q*Y + w. Return false if
                // even both minimal powers fail. If run=true, freeze one arm.
                auto caps=[&](W h,W f,W w,bool run)->bool{
                    auto ceil=[](W a,W b){return a/b+(a%b!=0);};
                    const W sx=s*q,sy=sp,wx=ceil(w,y0),wy=ceil(w,x0);
                    if(f>(TOP/2-wx)/sx || f>(TOP/2-wy)/sy){
                        if(!run)return true;
                        ++n.cap_gmp;
                        const Z h0=big(h),ax=big(f)*big(sx),ay=big(f)*big(sy);
                        const Z xc=2*(ax+big(wx))/h0,yc=2*(ay+big(wy))/h0;
                        arm_big(true,xc);arm_big(false,yc);
                        return true;
                    }
                    const W ax=f*sx,ay=f*sy,ax0=ceil(ax,x0),ay0=ceil(ay,y0);
                    if(h>ax0+ay0+ceil(wx,x0))return false;
                    const bool only_x=h>ay0,only_y=h>ax0;
                    if(only_x&&only_y){
                        const W xc=(ax+wx)/(h-ay0),yc=(ay+wy)/(h-ax0);
                        if(xc<x0||yc<y0)return false;
                        if(run){if(xc/x0<=yc/y0)arm(true,xc);else arm(false,yc);}
                    }else if(only_x){
                        const W xc=(ax+wx)/(h-ay0);
                        if(xc<x0)return false;
                        if(run)arm(true,xc);
                    }else if(only_y){
                        const W yc=(ay+wy)/(h-ax0);
                        if(yc<y0)return false;
                        if(run)arm(false,yc);
                    }else if(run){
                        arm(true,2*(ax+wx)/h);arm(false,2*(ay+wy)/h);
                    }
                    return true;
                };
                if(R>=W(q)+4){++n.outer_interior;caps(13*k+25*G,13*R+1,w0,true);}
                if(R%5==0||W(m)%R==0||s%R==0||(R<=PT&&comp[U(R)/2]))return;
                for(U f:{3,7,11,13,17,19,23,29,31,37})if(R>f&&R%f==0)return;
                const W cut=(2*G+k-1)/k;
                if(R>(cut-1)/R&&!caps(13*k,26*R+2,2*w0,false))return;
                ++n.outer_endpoint;
                const Z zR=big(R),zk=big(k),zG=big(G),r2=zR*zR;
                Z P=r2+zR+1;
                while(zk*P<=zG)P=P*r2+zR+1;
                const Z h=zk*P-zG,f=zR*P+1;
                const Z xc=2*(f*big(s*q)+big((w0+y0-1)/y0))/h;
                const Z yc=2*(f*big(sp)+big((w0+x0-1)/x0))/h;
                arm_big(true,xc);arm_big(false,yc);
            };
            qrange(p,std::max(W(p+2),lo),(2*sp+A-1)/A,"positive",test);
        }
    }
    std::cout<<"SUMMARY "<<limit<<" cores="<<n.cores<<" positive_first="<<n.first<<" negative_first="<<n.neg_first
             <<" negative_first_heights="<<n.negative_heights<<" q_positions="<<n.outer_q<<" wide_windows="<<n.wide
             <<" wide_q="<<n.wide_q<<" outer_negative="<<n.outer_negative<<" outer_interior="<<n.outer_interior
             <<" outer_endpoint="<<n.outer_endpoint<<" frozen_x="<<n.freeze_x<<" frozen_y="<<n.freeze_y
             <<" negative_pair="<<n.neg_q<<" positive_pair="<<n.pos_q<<" interior_tests="<<n.interior
             <<" endpoint_menus="<<n.end_menus<<" endpoint_tests="<<n.end_geometric
             <<" gmp="<<n.gmp<<" big_core="<<n.big_core<<" cap_gmp="<<n.cap_gmp
             <<" p_open="<<n.p_open<<" q_open="<<n.q_open<<" hits_or_controls="<<n.hits<<'\n';
    return n.p_open||n.q_open||n.hits;
}
