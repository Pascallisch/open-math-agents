// Exact independent GMP replay: N=3*m^2, m odd coprime to 15, excess six.
#include <algorithm>
#include <cassert>
#include <iostream>
#include <string>
#include <vector>
#include <gmpxx.h>
using Z=mpz_class;
using U=unsigned long;
struct Entry {Z square,n,d;};
std::vector<U> primes;
std::vector<std::vector<Entry>> bounds;
Z B,bad,lim;
U cut,small,visits=0,indexcuts=0,gcdcuts=0,rulecuts=0,nondeficient=0,terminal_tests=0,formal=0,uncovered=0,compound_extension=0;
bool rule;
bool terminal(const Z&A,const Z&S,U last) {
    const Z d=2*A-S,p=2*A/d,L=2*A-d*p;
    if(p<=last||p<7||L==0||A*p*p>B||p%2==0||p%3==0||p%5==0)return false;
    Z numerator=S+6*(p-1);
    if(numerator%L!=0)return false;
    ++terminal_tests;
    const Z power=numerator/L;
    if(power*A>B)return false;
    Z x=power;
    U k=0;
    while(x>1 && x%p==0){x/=p;++k;}
    if(x!=1||k<2||k%2)return false;
    assert(2*A*power+6==S*((power*p-1)/(p-1)));
    std::cout<<"FORMAL_TERMINAL "<<A*power<<" base "<<p<<" height "<<k<<std::endl;
    ++formal;
    return true;
}
bool can(U i,const Z&room,const Z&A,const Z&S) {
    if(i>=bounds.size())return true;
    const auto& row=bounds[i];
    auto it=std::upper_bound(row.begin(),row.end(),room,[](const Z& r,const Entry&e){return r<e.square;});
    assert(it!=row.begin());
    --it;
    return S*it->n>2*A*it->d;
}
void dfs(U i,U last,const Z&A,const Z&S,bool carry) {
    ++visits;
    if(S>=2*A){
        ++nondeficient;
        if(S==2*A+6){std::cout<<"FORMAL_PREFIX "<<A<<std::endl;++formal;}
        return;
    }
    Z gd;
    mpz_gcd(gd.get_mpz_t(),A.get_mpz_t(),S.get_mpz_t());
    if(gd!=1&&gd!=3){++gcdcuts;return;}
    terminal(A,S,last);
    const Z room=B/A;
    if(!can(i,room,A,S)){++indexcuts;return;}
    const Z P2=lim*lim;
    if(room>=P2*P2){
        ++compound_extension;
        Z t=room,n=1,d=1;
        while(t>=P2){t/=P2;n*=lim+1;d*=lim;}
        if(S*n>2*A*d){++uncovered;std::cout<<"UNRESOLVED_SHELL "<<A<<" sigma "<<S<<std::endl;}
    }
    for(U k=i;k<small;++k){
        const U p=primes[k];
        Z pw=Z(p)*p, sp=pw+p+1;
        const Z qlim=Z(p+2)*(p+2), power_cap=room/qlim;
        if(pw>power_cap)break;
        if(!can(k,room,A,S)){++indexcuts;break;}
        if(S%p==0)continue;
        const Z p2=pw;
        while(pw<=power_cap){
            bool ok=true,newcarry=carry;
            if(rule){
                Z v=sp;
                if(v%3==0){v/=3;if(carry||v%3==0)ok=false;newcarry=true;}
                if(ok && v%4!=1)ok=false;
                if(ok){mpz_gcd(gd.get_mpz_t(),bad.get_mpz_t(),v.get_mpz_t());if(gd!=1)ok=false;}
            }
            if(ok)dfs(k+1,p,A*pw,S*sp,newcarry);
            else ++rulecuts;
            sp+=pw*p+pw*p2;pw*=p2;
        }
    }
}
int main(int argc,char**argv) {
    assert(argc==4);
    B=Z(argv[1]);cut=std::stoul(argv[2]);lim=cut;
    rule=(std::string(argv[3])=="1");
    assert(B>=3&&cut>=100&&cut<=2000000);
    U top=cut+10000;
    std::vector<bool> comp(top+1);
    for(U p=2;p*p<=top;++p)if(!comp[p])for(U q=p*p;q<=top;q+=p)comp[q]=true;
    U extra=0;small=0;
    for(U p=7;p<=top;++p)if(!comp[p]){primes.push_back(p);if(p<=cut)++small;else ++extra;}
    U maxk=0;
    for(Z x=49;x<=B;x*=49)++maxk;
    assert(extra>maxk);
    bad=1;
    for(U i=0;i<std::min(U(400),small);++i)if(primes[i]%4==3)bad*=primes[i];
    bounds.resize(small+1);
    for(U i=0;i<=small;++i){
        Z m=1,n=1,d=1;
        auto&row=bounds[i];row.push_back({m,n,d});
        for(U j=i;j<primes.size();++j){
            Z p=primes[j];m*=p*p;
            if(m>B)break;
            n*=p;d*=p-1;row.push_back({m,n,d});
        }
    }
    dfs(0,3,3,4,false);
    std::cout<<"B "<<B<<" cutoff "<<cut<<" square_rule "<<rule<<" nodes "<<visits<<" g-pruned "<<gcdcuts<<" index-pruned "<<indexcuts
      <<" nondeficient "<<nondeficient<<" rule-cuts "<<rulecuts<<" integer-terminal-tests "<<terminal_tests
      <<" shell-checks "<<compound_extension<<" uncovered "<<uncovered<<" formal "<<formal<<'\n';
    return formal||uncovered?2:0;
}
