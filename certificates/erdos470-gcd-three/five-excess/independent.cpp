// Independent endpoint bitsets, translated residues, prime sieve, and integer comparisons.
#include <gmpxx.h>
#include <algorithm>
#include <cassert>
#include <iostream>
#include <numeric>
#include <set>
#include <vector>

using U = unsigned long;
using Z = mpz_class;
static_assert(sizeof(U)>=8);
const U P=665303, H=666435, M=443381204805UL, S=885993320448UL;
const U T=S-M, L=5*P;
const std::vector<U> excess={665286,1331718,2661198,442609454442UL,442611450354UL};
const std::vector<std::vector<U>> expected={
    {}, {666427,666431,666433,666437,666439}, {1329479,1995913},
    {442606793249UL,442608122717UL}, {442610118637UL}
};

std::vector<U> proper(U n) {
    std::vector<U> divisors;
    for(U d=1;d<=n/d;++d) {
        if(n%d) continue;
        divisors.push_back(d);
        if(d>1 && d!=n/d) divisors.push_back(n/d);
    }
    std::sort(divisors.begin(),divisors.end());
    return divisors;
}

Z cover(const std::vector<U>& ds,U ceiling) {
    Z bits=1;
    for(U d:ds) {
        if(d>ceiling) break;
        bits|=bits<<d;
        mpz_fdiv_r_2exp(bits.get_mpz_t(),bits.get_mpz_t(),ceiling+1);
    }
    return bits;
}

std::set<U> holes() {
    const auto dh=proper(H),dm=proper(M);
    U s=std::accumulate(dh.begin(),dh.end(),0UL);
    assert(s==665277 && std::accumulate(dm.begin(),dm.end(),0UL)==T);
    auto composed=dh;
    composed.push_back(H);
    for(U d:dh) composed.push_back(d*P);
    std::sort(composed.begin(),composed.end());
    assert(composed==dm);
    Z small=cover(dh,s);
    auto reachable=[&](long x) {
        return x>=0 && static_cast<U>(x)<=s && mpz_tstbit(small.get_mpz_t(),x);
    };
    // Every value kP+j in the middle uses one of the three representations in the note.
    for(U k=5;k<=s-3;++k) assert(reachable(k)&&reachable(k-1)&&reachable(k-2));
    const long shift=H-P;
    for(long j=0;j<static_cast<long>(P);++j)
        assert(reachable(j)||reachable(j-shift)||reachable(j+static_cast<long>(P)-shift));
    assert(2*((s-2)*P-1)>=T);
    Z ends=cover(dm,L-1);
    std::set<U> missing;
    for(U x=mpz_scan0(ends.get_mpz_t(),0);x<L;x=mpz_scan0(ends.get_mpz_t(),x+1)) {
        missing.insert(x);
        missing.insert(T-x);
    }
    assert(missing.size()==164);
    return missing;
}

std::vector<U> primes_to(U n) {
    std::vector<bool> flag(n+1,true);
    std::vector<U> ps;
    for(U p=2;p<=n;++p) {
        if(!flag[p]) continue;
        ps.push_back(p);
        if(p<=n/p) for(U x=p*p;x<=n;x+=p) flag[x]=false;
    }
    return ps;
}

bool prime(U n,const std::vector<U>& ps) {
    if(n<2) return false;
    for(U p:ps) {
        if(p>n/p) return true;
        if(n%p==0) return n==p;
    }
    assert(false); // The table must exceed the square root of every tested integer.
    return false;
}

Z power(const Z& n,U b) {
    Z z;
    mpz_pow_ui(z.get_mpz_t(),n.get_mpz_t(),b);
    return z;
}

U verify_rank(U E,const std::vector<U>& small,bool sq,U claim,const std::vector<U>& primes) {
    if(E<3000000) {
        U count=0;
        Z a=S,b=2*M;
        for(U q:primes) {
            if(q<=P || (q<=E && !std::binary_search(small.begin(),small.end(),q))) continue;
            if(sq && std::gcd(q+1,M/3)>1) continue;
            a*=sq?q+1:q;
            b*=sq?q:q-1;
            ++count;
            if(a>b) { assert(count==claim); return count; }
        }
        assert(false);
    }
    // Compare the all-class upper bound to 2 before and after the reported crossing.
    const U W=2*3*5*7*11, classes=sq?1*2*3*5*9:1*2*4*6*10;
    const U D=(E+1-W)*classes;
    Z num=S,den=2*M;
    for(U q:small) { num*=sq?q+1:q; den*=sq?q:q-1; }
    assert(num<den && claim>small.size());
    auto upper_above_two=[&](U n) {
        U k=n-small.size();
        return power(num,W)*power(Z(D)+W*k,classes)>power(den,W)*power(Z(D),classes);
    };
    assert(!upper_above_two(claim-1) && upper_above_two(claim));
    return claim;
}

int main() {
#ifdef NDEBUG
    return 2;
#endif
    auto gaps=holes();
    auto primes=primes_to(2800000);
    std::vector<U> survivors;
    for(U e:gaps)
        if(e%12==6 && e%9!=0 && std::gcd(e,M)==3 && std::gcd(e,S)==6)
            survivors.push_back(e);
    assert(survivors==excess);
    const std::vector<U> rank={581,1158,2323,384844742,384846477};
    const std::vector<U> sqrank={584,1166,2336,385470796,385472535};
    const std::vector<U> forced={1,1,7,7,5};
    for(std::size_t i=0;i<excess.size();++i) {
        U E=excess[i];
        std::vector<U> small,restricted;
        for(U gap:gaps) {
            if(gap>=E) break;
            U q=E-gap;
            if(q<=P || !prime(q,primes)) continue;
            if(3*q<=E && !gaps.count(E-3*q)) continue;
            assert(3*q>E);
            small.push_back(q);
        }
        std::sort(small.begin(),small.end());
        assert(small==expected[i]);
        assert(small.size()<2 || small[0]+small[1]>E);
        for(U q:small) if(std::gcd(q+1,M/3)==1) restricted.push_back(q);
        U common=std::gcd(E/6+1,M/3);
        assert(common==forced[i]);
        verify_rank(E,small,false,rank[i],primes);
        verify_rank(E,restricted,true,sqrank[i],primes);
        if(E>3000000) {
            assert(small.front()>400000000000UL && (rank[i]/5)*58>4460000000UL);
        }
        std::cout<<E<<" exceptions "<<small.size()<<" squarefree "<<restricted.size()
                 <<" minimum tail counts "<<rank[i]<<" "<<sqrank[i]
                 <<" terminal common divisor "<<common<<"\n";
    }
}
