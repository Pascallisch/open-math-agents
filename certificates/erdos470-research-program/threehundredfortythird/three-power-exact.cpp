// Exact small powers-of-three excess square-cofactor computation, for the branch with at most one base >= cut.
#include <gmpxx.h>
#include <algorithm>
#include <cassert>
#include <cstdint>
#include <iostream>
#include <vector>
using Z=mpz_class;
using U=uint64_t;
struct Entry{Z val,den;};
std::vector<unsigned> primes,bad;
std::vector<std::vector<Entry>> pref,powers;
Z B;
unsigned E;
U cut,nodes=0,gc=0,index_pruned=0,def=0,terminal=0,cand=0;
bool splitclass(unsigned r){
    r%=24;return E==3||E==27 ? (r==1||r==5||r==7||r==11) : (r==1||r==11||r==17||r==19);
}
bool admissible(unsigned p,unsigned e) {
    unsigned r=0;
    for(unsigned j=0;j<=e;++j)r=(p*r+1)%24;
    if(!splitclass(r))return false;
    for(auto q:bad){
        r=0;
        for(unsigned j=0;j<=e;++j)r=(p*r+1)%q;
        if(!r)return false;
    }
    return true;
}
void terminal_power(const Z&A,const Z&S,const Z&room,const Z&d,const Z&p,unsigned last){
    if(p<=last||p<5||p%2==0||p*p>room)return;
    const Z L=2*A-d*p,R=S+E*(p-1);
    if(L<=0||R%L!=0)return;
    const Z Q=R/L;
    if(Q>room)return;
    Z y=Q;
    unsigned e=0;
    while(y>1&&y%p==0){y/=p;++e;}
    if(y!=1||e<2||e%2)return;
    if(p.fits_ulong_p()&&p.get_ui()<cut&&!admissible(p.get_ui(),e))return;
    ++terminal;
    if(!mpz_probab_prime_p(p.get_mpz_t(),25))return;
    const Z N=A*Q;
    assert(S*((Q*p-1)/(p-1))==2*N+E);
    ++cand;
    std::cout<<"CANDIDATE "<<N<<" E "<<E<<" prefix "<<A<<" prime "<<p<<" exponent "<<e<<std::endl;
}
void solve(const Z&A,const Z&S,const Z&room,unsigned last){
    const Z d=2*A-S,p0=2*A/d;
    terminal_power(A,S,room,d,p0,last);
    if(d*5<=E){
        const Z upper=E/d;
        assert(upper<=81);
        for(unsigned p=5;p<=upper.get_ui();p+=2){
            if(p!=p0)terminal_power(A,S,room,d,Z(p),last);
        }
    }
}
void dfs(size_t i,const Z&A,const Z&S,unsigned last){
    ++nodes;
    if(S>=2*A){++def;return;}
    Z g;
    mpz_gcd(g.get_mpz_t(),A.get_mpz_t(),S.get_mpz_t());
    if(g!=1){++gc;return;}
    const Z room=B/A;
    solve(A,S,room,last);
    for(size_t j=i;j<pref.size();++j){
        const U p=primes[j],nxt=(p+2)*(p+2);
        const Z cap=room/nxt;
        if(p*p>cap)break;
        const auto&T=pref[j];
        const auto& f=*(std::upper_bound(T.begin(),T.end(),room,
               [](const Z&x,const Entry&v){return x<v.val;})-1);
        if(S*f.val<=2*A*f.den){++index_pruned;break;}
        if(S%p==0)continue;
        for(auto &e:powers[j]){
            if(e.val>cap)break;
            dfs(j+1,A*e.val,S*e.den,p);
        }
    }
}
int main(int argc,char **argv){
    assert(argc==4);
    E=std::stoul(argv[3]);assert(E==3||E==9||E==27||E==81);
    B=Z(argv[1]);cut=std::stoul(argv[2]);
    assert(cut>=100&&cut<=100000);
    std::vector<bool> sieve(cut+10001);
    for(U p=2;p*p<sieve.size();++p)if(!sieve[p])
        for(U k=p*p;k<sieve.size();k+=p)sieve[k]=true;
    for(U p=5;p<sieve.size();++p)if(!sieve[p]){
        primes.push_back(p);
        if(p<=503&&!splitclass(p))bad.push_back(p);
    }
    const size_t n=std::lower_bound(primes.begin(),primes.end(),cut)-primes.begin();
    U rank=0;
    for(Z v=25;v<=B;v*=25)++rank;
    assert(primes.size()-n>rank);
    pref.resize(n);powers.resize(n);
    for(size_t i=0;i<n;++i){
        auto&T=pref[i];
        T.push_back({1,1});
        for(size_t j=i;j<primes.size();++j){
            const U p=primes[j];
            Z x=T.back().val*(p*p),y=T.back().den*p*(p-1);
            if(x>B)break;
            T.push_back({x,y});
        }
        const U p=primes[i];
        Z Q=(p*p);
        for(unsigned e=2;Q<=B;Q*=p*p,e+=2){
            if(admissible(p,e))powers[i].push_back({Q,(Q*p-1)/(p-1)});
        }
    }
    dfs(0,1,1,1);
    std::cout<<"E "<<E<<" B "<<B<<" cut "<<cut<<" nodes "<<nodes<<" gcd "<<gc<<" deficient "<<def
     <<" index "<<index_pruned<<" terminals "<<terminal<<" candidates "<<cand<<std::endl;
    return cand!=0;
}
