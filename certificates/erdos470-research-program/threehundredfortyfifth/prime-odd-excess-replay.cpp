// Independent GMP replay, grouping supports by their least unused base.
#include <gmpxx.h>
#include <algorithm>
#include <cassert>
#include <iostream>
#include <set>
#include <vector>
using Z=mpz_class;
using U=unsigned long;
std::vector<U> primes, banned;
Z bound, shellBound, thresholdN=2, thresholdD=1;
U E,P, m, shellNodes=0, mainNodes=0, shellHits=0, terminals=0;
bool split(U v) {
    v%=m;
    if(E==5) switch(v){case 1:case 7:case 9:case 11:case 13:case 19:case 23:case 37:return true;default:return false;}
    switch(v){case 1:case 3:case 5:case 9:case 13:case 15:case 19:case 23:case 25:case 27:case 39:case 45:return true;default:return false;}
}
bool valid(const Z &s) {
    if(!split(mpz_fdiv_ui(s.get_mpz_t(),m)))return false;
    for(U q:banned)if(mpz_divisible_ui_p(s.get_mpz_t(),q))return false;
    return true;
}
// An abundance upper bound from the cheapest possible ordered support.
// Return true only if the optimistic abundancy is strictly above the threshold.
bool promising(size_t j,const Z&room,Z left,Z right) {
    Z budget=1;
    for(;j<primes.size();++j) {
        U p=primes[j];
        budget*=p*p;
        if(budget>room)return left>right;
        left*=p;right*=p-1;
        if(left>right)return true;
    }
    std::abort();
}
void finish(const Z&A,const Z&S,const Z&room,U last) {
    Z d=2*A-S;
    // ell<d fixes the quotient. Otherwise the geometric sum bound
    // reduces the finite search to all integers p<=E/d.
    std::set<Z> bases={Z(2*A/d)};
    for(U p=3;Z(p)*d<=E;p+=2)bases.insert(Z(p));
    for(const auto &p:bases) {
        if(p<=last||p==E||mpz_even_p(p.get_mpz_t())||p*p>room)continue;
        // Rebuild the exact geometric series and test the original equality.
        Z q=p*p, s=q+p+1, ell=2*A-d*p;
        if(ell<=0)continue;
        while(q<=room) {
            Z diff=S*s-2*A*q;
            if(diff>E)break;
            if(diff==E && valid(s)) {
                ++terminals;
                std::cout<<"FORMAL HIT "<<A<<" "<<p<<" "<<q<<'\n';
            }
            s=s*p*p+p+1;
            q*=p*p;
        }
    }
}
void visit(bool shell,size_t start,const Z&A,const Z&S,U last) {
    ++(shell?shellNodes:mainNodes);
    if(S>=2*A)return;
    Z g;
    mpz_gcd(g.get_mpz_t(),S.get_mpz_t(),A.get_mpz_t());
    if(g!=1)return;
    Z room=(shell?shellBound:bound)/A;
    Z left=shell?Z(S*thresholdD):S, right=shell?Z(A*thresholdN):Z(2*A);
    if(shell && left>right) {++shellHits; std::cout<<"SHELL HIT "<<A<<" "<<S<<'\n';}
    if(!shell)finish(A,S,room,last);
    for(size_t j=start;j<primes.size()&&primes[j]<P;++j) {
        U p=primes[j], next=p+2;
        Z blockBudget=shell?room:Z(room/(next*next));
        if(Z(p*p)>blockBudget || !promising(j,room,left,right))break;
        if(mpz_divisible_ui_p(S.get_mpz_t(),p))continue;
        for(Z q=p*p,s=1+p+p*p;q<=blockBudget;q*=p*p,s=s*(p*p)+p+1)
            if(valid(s))visit(shell,j+1,A*q,S*s,p);
    }
}
int main(int argc,char**argv) {
    assert(argc==4);
    E=std::stoul(argv[1]);assert(E==5||E==7);
    m=8*E; bound=Z(argv[2]); P=std::stoul(argv[3]); assert(P>=100&&P<=1000000);
    const U end=P+10000;
    std::vector<bool> composite(end+1);
    for(U p=2;p*p<=end;++p)
        if(!composite[p])for(U q=p*p;q<=end;q+=p)composite[q]=true;
    for(U p=3;p<=end;p+=2)if(!composite[p]) {
        if(p!=E)primes.push_back(p);
        if(p<=599&&!split(p))banned.push_back(p);
    }
    for(Z q=Z(P)*P;q<=bound;q*=Z(P)*P) {thresholdN*=P-1;thresholdD*=P;}
    shellBound=bound/(Z(P)*P*P*P);
    visit(true,0,1,1,1);
    if(!shellHits)visit(false,0,1,1,1);
    std::cout<<"E "<<E<<" B "<<bound<<" P "<<P<<" shell nodes "<<shellNodes<<" shell hits "<<shellHits
             <<" main nodes "<<mainNodes<<" formal hits "<<terminals<<'\n';
    return shellHits?4:terminals?5:0;
}
