// Verify every supplied divisor and both endpoint proofs without PARI or Python.
#include <algorithm>
#include <array>
#include <cassert>
#include <iostream>
#include <numeric>
#include <sstream>
#include <string>
#include <vector>
#include <gmpxx.h>

using Integer = mpz_class;
constexpr int V=9018009, Y=18034354, K=22021, X=22022;
const std::array<int,14> orders{3,5,7,11,13,17,19,23,29,31,37,41,43,47};

Integer ipow(Integer base, int n) {
    Integer answer=1;
    while (n) {
        if (n&1) answer*=base;
        base*=base;
        n/=2;
    }
    return answer;
}

int jacobi(Integer a, Integer n) {
    assert(n>0 && (n&1)!=0);
    int sign=1;
    while (a!=0) {
        while ((a&1)==0) {
            a>>=1;
            if ((n&7)==3 || (n&7)==5) sign=-sign;
        }
        if ((n&3)==3 && (a&3)==3) sign=-sign;
        Integer tmp=n%a;
        n=a;
        a=tmp;
    }
    return n==1?sign:0;
}

struct Input { int prime, cost; bool cubic, quintic; };
struct Check { int rank,cubic,either,weight,bdigits,ndigits; long lambda; };
const std::array<Check,8> cases{{
  {410,225,136,474,12298,36907,8516125133802637},
  {411,70,0,78,6804,20426,72914694780725667},
  {412,0,0,0,0,0,0}, {814,0,0,0,0,0,0},
  {815,49,0,50,12520,37575,52722671716041983},
  {816,158,0,177,14302,42921,36386896145275332},
  {817,287,27,416,17642,52940,16516603930263922},
  {818,467,277,980,25678,77048,4219876139616292}
}};

bool allowed(const std::vector<Input>& edge, bool upper, int rank, int budget, bool either) {
    Integer n=1,d=1;
    int used=0;
    for (auto x : edge) {
        if (!(x.cubic || (either && x.quintic))) {
            if (budget==0) continue;
            --budget;
        }
        Integer p=x.prime;
        if (upper) { n*=p*p+p+1; d*=p*p; }
        else { n*=p; d*=p-1; }
        if (++used==rank) break;
    }
    assert(used==rank);
    if (upper) return K*n < X*d;
    const Integer b=ipow(V+1,2*rank);
    return K*b*n > (X*b-1)*d;
}

int main() {
    std::vector<bool> prime(Y+1,true);
    for (int j=2;j*j<=Y;++j) if (prime[j])
        for (int k=j*j;k<=Y;k+=j) prime[k]=false;
    std::array<std::vector<Input>,2> side;
    int cursor=V+1;
    std::string line;
    while (std::getline(std::cin,line)) {
        if (cursor>V+260000 && cursor<Y-260000) cursor=Y-260000;
        while (!prime[cursor]) {
            ++cursor;
            if (cursor>V+260000 && cursor<Y-260000) cursor=Y-260000;
        }
        std::replace(line.begin(),line.end(),',',' ');
        std::istringstream values(line);
        int p; values>>p; assert(p==cursor++);
        Integer witness;
        int i=0,cost=25;
        bool cubic=false,quintic=false;
        while (values>>witness) {
            assert(i<int(orders.size()));
            int m=orders[i];
            if (witness==0) {
                if (i==0) cubic=true;
                if (i==1) quintic=true;
                cost=std::min(cost,(m-3)/2);
            } else {
                Integer polynomial=1;
                for (int j=1;j<m;++j) polynomial=polynomial*p+1;
                if (witness==-1) witness=polynomial;
                assert(witness>1 && polynomial%witness==0);
                int mod=Integer(witness%X).get_si();
                assert(std::gcd(X,mod)>1 || jacobi(182,witness)!=1);
            }
            ++i;
        }
        assert(i>=2 && (i==int(orders.size()) || cost<25));
        side[p>V+260000].push_back({p,cost,cubic,quintic});
    }
    assert(side[0].size()==16244 && side[1].size()==15625);
    assert(side[1].back().prime==18034351);
    std::reverse(side[1].begin(),side[1].end());
    const Integer scale=ipow(10,26), denominator=60*ipow(K,6);
    Integer numerator=0;
    for (int j=1;j<=6;++j) numerator+=(j%2?1:-1)*(60/j)*ipow(K,6-j);
    const Integer target=scale*numerator/denominator;
    for (const auto &c:cases) {
        bool upper=c.rank>500;
        const auto &edge=side[upper];
        for (bool either:{false,true}) {
            int cap=either?c.either:c.cubic;
            assert(allowed(edge,upper,c.rank,cap,either));
            if (cap) assert(!allowed(edge,upper,c.rank,cap-1,either));
        }
        if (c.lambda==0) { std::cout<<c.rank<<" 0 0\n"; continue; }
        std::vector<Integer> scores;
        int zeros=0;
        for (auto x:edge) {
            Integer p=x.prime;
            Integer n=scale*(2*p+1)/(2*p*p);
            scores.push_back((upper?-n:n)-Integer(c.lambda)*x.cost);
            zeros+=(x.cost==0);
        }
        assert(zeros>=c.rank);
        std::sort(scores.begin(),scores.end(),std::greater<Integer>());
        Integer score=std::accumulate(scores.begin(),scores.begin()+c.rank,Integer(0));
        Integer margin=(2*c.rank*scale+ipow(V,3)-1)/ipow(V,3)+c.rank+5;
        Integer lower=(upper?-target:target)-margin-score;
        assert((lower+c.lambda-1)/c.lambda==c.weight);
        int p0=V+1;
        if (upper) {
            Integer top=1,bot=1;
            for (int i=0;i<c.rank-1;++i) {
                Integer p=edge[i].prime;
                top*=p*p+p+1; bot*=p*p;
            }
            assert(X*bot>K*top);
            p0=std::max(p0,int(Integer(K*top/(X*bot-K*top)+1).get_si()));
        }
        Integer bound=ipow(c.rank*K,2*c.rank)*ipow(p0,2*c.weight);
        Integer exterior=Integer(V)*X*X*ipow(bound,3);
        assert(ipow(10,c.bdigits-1)<=bound && bound<ipow(10,c.bdigits));
        assert(ipow(10,c.ndigits-1)<=exterior && exterior<ipow(10,c.ndigits));
        std::cout<<c.rank<<' '<<c.cubic<<' '<<c.either<<' '<<2*c.rank+2*c.weight
                 <<' '<<p0<<' '<<c.bdigits<<' '<<c.ndigits<<'\n';
    }
}
