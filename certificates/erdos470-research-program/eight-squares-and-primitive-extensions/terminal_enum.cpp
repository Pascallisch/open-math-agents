#include <gmpxx.h>
#include <algorithm>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <string>
#include <vector>
using Z=mpz_class;
using U=unsigned long;
struct Row { Z a,d; U lo,hi; };
struct Residues {
    U m; std::vector<bool> possible;
    Residues(const Row& row,U mod):m(mod),possible(mod,false) {
        U av=mpz_fdiv_ui(row.a.get_mpz_t(),m),dv=mpz_fdiv_ui(row.d.get_mpz_t(),m);
        std::vector<bool> squares(m,false);
        for(U i=0;i<m;++i)squares[i*i%m]=true;
        for(U x=0;x<m;++x) {
            U b=av*(x*x+x+1)%m;
            U dd=(dv*x*x+m*m-av*((x+1)%m))%m;
            possible[x]=squares[(b*b+4*dd*(b+m-1))%m];
        }
    }
};
struct Counts { U candidates=0,roots=0,hits=0; };
void replay(const Row& r,const std::vector<unsigned>& primes,Counts& count) {
    std::vector<Residues> tests;
    for(U m:{64,7,11,13,17,19,23,31,37,41,43,47})tests.emplace_back(r,m);
    auto end=std::upper_bound(primes.begin(),primes.end(),r.hi);
    for(auto it=std::lower_bound(primes.begin(),end,r.lo);it!=end;++it) {
        U x=*it;
        ++count.candidates;
        bool pass=true;
        for(const auto& t:tests)if(!t.possible[x%t.m]){pass=false;break;}
        if(!pass)continue;
        Z a=r.a*(x*x+x+1), d=r.d*(x*x)-r.a*(x+1);
        if(d<=0)continue;
        ++count.roots;
        Z rad=a*a+4*d*(a-1),u,rem;
        mpz_sqrtrem(u.get_mpz_t(),rem.get_mpz_t(),rad.get_mpz_t());
        if(rem!=0)continue;
        Z n=u+a,den=2*d;
        if(n%den!=0)continue;
        Z y=n/den;
        if(y<=x)continue;
        if(d*y*y!=a*(y+1)-1)throw std::runtime_error("root substitution");
        ++count.hits;std::cout<<"integer final "<<x<<" "<<y<<std::endl;
    }
}
int main(int argc,char** argv){
    if(argc!=2)return 2;
    std::ifstream f(argv[1]);std::vector<Row> rows;Row r;U cap=50;
    while(f>>r.a>>r.d>>r.lo>>r.hi){rows.push_back(r);cap=std::max(cap,r.hi);}
    if(rows.empty() || !f.eof() || cap>=400000000UL)return 2;
    std::vector<bool> composite(cap/2+1,false);
    for(U x=3;x*x<=cap;x+=2)if(!composite[x/2])
        for(U j=x*x;j<=cap;j+=2*x)composite[j/2]=true;
    std::vector<unsigned> primes;
    for(U x=23;x<=cap;x+=6)if(!composite[x/2])primes.push_back(x);
    // Plant a positive equation in the same terminal path.
    U x=23,y=41,s=(x*x+x+1)*(y*y+y+1),v=x*x*y*y;
    Z a,sm=s,vm=v;mpz_invert(a.get_mpz_t(),sm.get_mpz_t(),vm.get_mpz_t());
    Z b=(a*sm-1)/vm;
    Counts planted;replay({a,b-a,x,x},primes,planted);
    if(planted.hits!=1)return 3;
    Counts count;
    for(const auto& row:rows) {
        replay(row,primes,count);
        if(count.hits){std::ofstream("ALERT-terminal.txt")<<row.a<<" "<<row.d<<" "<<row.lo<<" "<<row.hi<<std::endl;return 4;}
    }
    std::cout<<"intervals "<<rows.size()<<" max prime bound "<<cap<<" candidate primes "
             <<count.candidates<<" exact terminal tests "<<count.roots<<" hits "<<count.hits<<std::endl;
}
