// Exact E=6, 5-free and 9|N. Enumerate deficient unitary prefixes, invert last prime.
#include <algorithm>
#include <cassert>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <string>
#include <vector>
#include <gmpxx.h>
using Z=mpz_class;
using U=uint64_t;
struct Entry { Z n,d; };
Z B,num,den;
std::vector<unsigned>P;
std::vector<std::vector<Entry>> S;
std::ofstream shellout;
U visits=0,gcdprune=0,indexprune=0,inverse1=0,inverseN=0,formal=0,composite=0,hits=0,shellleaves=0,nroots=0;
unsigned cut;
bool shell;

void rootcheck(const Z& A,const Z& sum,const Z&p,const Z& pe,unsigned e,unsigned last){
    if(p<=last||p<7||pe*A>B||p%2==0||p%3==0||p%5==0)return;
    const Z N=A*pe;
    assert(2*N+6==sum*((pe*p-1)/(p-1)));
    ++formal;
    if(!mpz_probab_prime_p(p.get_mpz_t(),25)){++composite;return;}
    ++hits;
    std::cout<<"CANDIDATE "<<N<<" prefix "<<A<<" sigma "<<sum<<" p "<<p<<" exponent "<<e<<std::endl;
}
void terminal(const Z&A,const Z&S,unsigned last){
    const Z d=2*A-S;
    assert(d>0);
    if(S>6&&(S-6)%d==0){
        ++inverse1;
        const Z p=(S-6)/d;
        rootcheck(A,S,p,p,1,last);
    }
    const Z p=(2*A)/d,l=2*A-d*p;
    if(p<=last||p<7||l<=0||A*p*p>B||p%2==0||p%3==0||p%5==0)return;
    const Z t=S+6*(p-1);
    if(t%l!=0)return;
    const Z pe=t/l;
    if(A*pe>B)return;
    ++inverseN;
    Z q=pe;
    unsigned e=0;
    while(q>1&&q%p==0){q/=p;++e;}
    if(q==1&&e>=2)rootcheck(A,S,p,pe,e,last);
}
void dfs(unsigned i,unsigned last,const Z&N,const Z&sig){
    ++visits;
    if(sig>=2*N){++indexprune;return;}
    Z g;
    mpz_gcd(g.get_mpz_t(),N.get_mpz_t(),sig.get_mpz_t());
    if(g!=1&&g!=3){++gcdprune;return;}
    const Z left=sig*den,right=N*num,room=B/N;
    if(shell){
        if(left>right){++shellleaves;shellout<<N<<' '<<sig<<' '<<2*N-sig<<'\n';}
    }else terminal(N,sig,last);
    for(unsigned j=i;j<P.size();++j){
        const auto p=P[j];
        if(p>=cut||p>room)break;
        if(!shell&&Z(p)*(p+2)>room)break;
        const auto &T=S[j];
        auto it=std::upper_bound(T.begin(),T.end(),room,[](const Z &r,const Entry &e){return r<e.n;});
        assert(it!=T.begin());--it;
        if(left*it->n<=right*it->d)break;
        // The division of any descendant full divisor sum by its existing factors is exact.
        if(sig%p==0)continue;
        Z pp=p,sp=1+p;
        const Z power_cap=shell?room:Z(room/(p+2));
        while(pp<=power_cap){
            dfs(j+1,p,N*pp,sig*sp);
            pp*=p;sp+=pp;
        }
    }
}
int main(int argc,char **argv){
    assert(argc==7);
    const std::string mode=argv[1];assert(mode=="main"||mode=="shell");
    shell=mode=="shell"; B=Z(argv[2]);cut=std::stoul(argv[3]);num=Z(argv[4]);den=Z(argv[5]);
    if(shell){shellout.open(argv[6],std::ios::out);assert(shellout);}
    else{assert(num==2&&den==1);}
    assert(cut>=100&&cut<=10000000&&B>9);
    unsigned top=cut+10000;
    std::vector<bool> comp(top+1);
    for(unsigned p=2;p*p<=top;++p)if(!comp[p])for(unsigned q=p*p;q<=top;q+=p)comp[q]=true;
    unsigned beyond=0;
    for(unsigned p=7;p<=top;++p)if(!comp[p]){P.push_back(p);beyond+=p>=cut;}
    unsigned maxk=0;
    for(Z q=7;q<=B;q*=7)++maxk;
    assert(beyond>maxk);
    unsigned numsmall=0;
    while(numsmall<P.size()&&P[numsmall]<cut)++numsmall;
    S.resize(numsmall);
    for(unsigned i=0;i<numsmall;++i){
        auto &T=S[i];
        T.push_back({1,1});
        Z a=1,b=1;
        for(unsigned j=i;j<P.size();++j){
            a*=P[j];
            if(a>B)break;
            b*=P[j]-1;
            T.push_back({a,b});
        }
    }
    Z Q=3,SQ=4;
    while(Q<=B/3){
        Q*=3;SQ+=Q;
        if(Q>B)break;
        ++nroots;
        dfs(0,3,Q,SQ);
    }
    std::cout<<"mode "<<mode<<" B "<<B<<" cut "<<cut<<" threshold "<<num<<"/"<<den
       <<" 3-roots "<<nroots<<" nodes "<<visits<<" g-pruned "<<gcdprune<<" nondeficient "<<indexprune
       <<" inverse singleton integer "<<inverse1<<" inverse higher integer "<<inverseN<<" formal "<<formal
       <<" composite "<<composite<<" candidates "<<hits<<" shell "<<shellleaves<<'\n';
    return hits!=0;
}
