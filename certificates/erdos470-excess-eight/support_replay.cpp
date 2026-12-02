// Independent replay for 3-divisible odd candidates of excess eight with 5 and 7 absent.
#include <gmpxx.h>
#include <algorithm>
#include <cassert>
#include <cstdint>
#include <iostream>
#include <limits>
#include <set>
#include <vector>
using Z=mpz_class;
using Q=mpq_class;
using U=unsigned long;
using namespace std;
struct Search {
  vector<U> bases;
  unsigned k;
  unsigned long long boxes=0, terminal=0;
  explicit Search(unsigned k):k(k){}
  static Z power(U p,unsigned a){Z z;mpz_ui_pow_ui(z.get_mpz_t(),p,a);return z;}
  static bool prime(U p){
    for(U v=3;v<=p/v;v+=2) if(p%v==0)return false;
    return p>=3 && p%2;
  }
  static U boundU(const Z& a){assert(a>=0 && a.fits_ulong_p());return a.get_ui();}
  static Q rat(const Z& a,const Z& b){Q r(a,b);r.canonicalize();return r;}
  // A bitmask marks exponents still free to grow. Lower exponents need only have the right parity.
  Q box(U special, vector<unsigned>& e,unsigned free, set<U>* last) {
    ++boxes; Z n=1,s=1,A=1,B=1;size_t split=0;unsigned long best=~0UL;
    for(size_t i=0;i<bases.size();++i){
      U p=bases[i];Z pw=power(p,e[i]),v=(pw*p-1)/(p-1);
      n*=pw; s*=v;
      if(free&(1U<<i)){
        A*=p;B*=p-1;
        // A different fair rule: refine the least number of binary digits contributed by p^(a+1).
        U score=(e[i]+1)*(sizeof(U)*8-__builtin_clzl(p));
        if(score<best){best=score;split=i;}
      }else{
        for(auto q:bases)if(mpz_divisible_ui_p(v.get_mpz_t(),q))return 0;
        A*=v;B*=pw;
      }
    }
    if(s>=2*n){
      // Further exponent increments add the divisor sum of a nontrivial other factor.
      if(special && s==2*n+8){cerr<<"witness n="<<n<<"\n";abort();}
      return 0;
    }
    if(A<2*B) {
      if(!last) return rat(A,B);
      // A coarse lower bound is R_lower/(2-R_lower)-8 even for an Euler final block.
      Z low=s/(2*n-s)-8, high=(2*B)/(2*B-A);
      if(low<bases.back()+1)low=bases.back()+1;
      if(high<low)return 0;
      if(high-low<=192 || free==0){
        U l=boundU(low),h=boundU(high);for(U p=(l|1);p<=h;p+=2)
          if(p>7 && (special||p%12==1)&&prime(p)) last->insert(p);
        return 0;
      }
    }
    assert(free);
    Q finite=box(special,e,free^ (1U<<split),last);
    e[split]+=bases[split]==special?4:2;
    Q more=box(special,e,free,last);
    e[split]-=bases[split]==special?4:2;
    return max(finite,more);
  }
  void visit(U special){
    vector<unsigned> e;unsigned free=0;
    for(U p:bases){
      if(special && (special+1)%p==0)return;
      free=2*free+1;e.push_back(p==special?1:2);
    }
    unsigned remain=k-bases.size();
    if(remain==0){++terminal;box(special,e,free,nullptr);return;}
    if(remain==1){
      set<U> candidates;
      box(special,e,free,&candidates);
      for(U p:candidates){bases.push_back(p);visit(special?special:p);bases.pop_back();}
      return;
    }
    Q top=box(special,e,free,nullptr);
    if(top==0)return;
    U start=max(11UL,bases.back()+2);
    for(U p=start;top.get_num()*power(p,remain)>2*top.get_den()*power(p-1,remain);p+=2){
      if(!prime(p))continue;
      bases.push_back(p);visit(special);
      if(!special && p%12==1)visit(p);
      bases.pop_back();
    }
  }
};
int main(int argc,char**argv){
  if(argc!=2)return 1;
  unsigned k=stoul(argv[1]);
  assert(2<=k && k<=20);
  Search s(k);
  s.bases.push_back(3);
  s.visit(0);
  cout<<"Supports through "<<k<<", terminal Euler choices "<<s.terminal<<", exponent boxes "<<s.boxes<<endl;
}
