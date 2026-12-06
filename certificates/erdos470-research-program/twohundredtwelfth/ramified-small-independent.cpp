// Independent base-first exhaustion. Modular s-th power tests then exact roots.
#include <gmpxx.h>
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <iostream>
#include <map>
#include <set>
#include <vector>
using u=unsigned;
using L=std::uint64_t;
u powm(u x,u a,u r){
  L ans=1,b=x%r;
  for(;a;a>>=1,b=b*b%r) if(a&1)ans=ans*b%r;
  return u(ans);
}
mpz_class basepower(u b,u n){
  mpz_class a;mpz_ui_pow_ui(a.get_mpz_t(),b,n);return a;
}
int main(){
  constexpr u cap=100000;
  std::vector<bool> isprime(cap+1,true);
  isprime[0]=isprime[1]=false;
  for(u i=2;i*i<=cap;++i)if(isprime[i])
    for(u j=i*i;j<=cap;j+=i)isprime[j]=false;
  std::vector<u> P;
  for(u i=2;i<=cap;++i)if(isprime[i])P.push_back(i);
  auto prime=[&](u n){
    if(n<=cap)return bool(isprime[n]);
    for(u d:P){if(L(d)*d>n)break;if(n%d==0)return false;}
    return true;
  };
  std::map<u,u> pure;
  for(u x:P)if(x!=2)for(u n:{3,5,7,11}){
    mpz_class a=(basepower(x,n)-1)/(x-1);
    if(a>49999)break;
    if(a>313 && isprime[a.get_ui()])assert(pure.emplace(a.get_ui(),x).second);
    if(n==11)assert(a>49999);
  }
  constexpr u fences=7;
  std::vector<std::array<u,fences>> test(cap+1);
  for(u s:P)for(u n=1,k=0;k<fences;++n){
    L t=2*L(s)*n+1;
    assert(t<900000000);
    if(prime(t))test[s][k++]=t;
  }
  unsigned pairs=0,pureA=0,pureB=0,base5=0,exactroots=0,powers=0,possible_bases=0,base3B=0;
  std::vector<std::pair<u,u>> pure_pairs;
  for(u x:P)if(x>635){
    u q=0;
    // A>313 is unique here because x-1<=99999<317^2.
    for(u d:P){
      if(d>=(x+1)/2)break;
      if(d>313 && (x-1)%d==0){q=d;break;}
    }
    if(!q)continue;
    assert(q<50000 && x>=2*q+1);
    ++pairs;
    mpz_class U=(basepower(x,q)-1)/(L(q)*(x-1));
    assert(U>1);
    // If U=B^a for primitive prime B>=2q+1, then a<2q.
    for(u s:P){
      if(s>=2*q)break;
      bool ok=true;
      for(u r:test[s]){
        if(r==q || x%r==1)continue;
        u z=(powm(x,q,r)+r-1)%r;
        if(!z)continue;
        u d=L(q%r)*((x+r-1)%r)%r;
        assert(d);
        u inv=powm(d,r-2,r);
        u v=L(z)*inv%r;
        if(powm(v,(r-1)/s,r)!=1){ok=false;break;}
      }
      if(ok){
        ++exactroots;
        mpz_class rt;
        if(mpz_root(rt.get_mpz_t(),U.get_mpz_t(),s)){
          ++powers;std::cout<<"power "<<q<<" "<<x<<" "<<s<<"\n";
        }
      }
    }
    if(q==19531){
      ++base5;std::cout<<"base 5 at small output "<<q<<" "<<x<<"\n";
    }
    if(mpz_fdiv_ui(U.get_mpz_t(),5)==1){
      mpz_class C=4*U+1, rest, b(5);
      const auto n=mpz_remove(rest.get_mpz_t(),C.get_mpz_t(),b.get_mpz_t());
      if(rest==1 && n>=3 && n%2 && n<1000000 && prime(n)){
        ++base5;std::cout<<"base 5 at large output "<<q<<" "<<x<<" "<<n<<"\n";
      }
    }
    if(mpz_fdiv_ui(U.get_mpz_t(),3)==1){
      mpz_class C=2*U+1, rest, b(3);
      const auto n=mpz_remove(rest.get_mpz_t(),C.get_mpz_t(),b.get_mpz_t());
      if(rest==1 && n>=3 && n%2 && n<1000000 && prime(n)){
        ++base3B;std::cout<<"base 3 at large output "<<q<<" "<<x<<" "<<n<<"\n";
      }
    }
    if(!pure.count(q))continue;
    ++pureA;pure_pairs.emplace_back(q,x);
    for(u y:P)if(y!=2 && y!=x && y!=pure[q] && mpz_fdiv_ui(U.get_mpz_t(),y)==1){
      ++possible_bases;
      u lo=0,hi=mpz_sizeinbase(U.get_mpz_t(),2)+1;
      while(hi-lo>1){
        u mid=(lo+hi)/2;
        if(basepower(y,mid)<=U)lo=mid;
        else hi=mid;
      }
      if(hi%2 && prime(hi) && basepower(y,hi)==(y-1)*U+1){
        ++pureB;std::cout<<"pure B compatible "<<q<<" "<<x<<" "<<y<<" "<<hi<<"\n";
      }
    }
  }
  std::sort(pure_pairs.begin(),pure_pairs.end());
  for(auto [q,x]:pure_pairs)std::cout<<"possible pure A "<<q<<" "<<x<<"\n";
  std::cout<<"pairs "<<pairs<<" exact root tests "<<exactroots<<" powers "<<powers
    <<" possible pure A "<<pureA<<" inverse exponent tests "<<possible_bases
    <<" pure B partners "<<pureB<<" even base-5 partners "<<base5<<" base-3 large-output partners "<<base3B<<"\n";
  assert(pairs==4912 && powers==0 && pureA==26 && possible_bases==121 && pureB==0 && base5==0 && base3B==0);
}
