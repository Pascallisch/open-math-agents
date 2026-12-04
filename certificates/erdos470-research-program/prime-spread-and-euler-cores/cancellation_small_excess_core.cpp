// Exhaust the two nontrivial cancellation curves at E=18,30 over an interval of odd square roots.
#include <algorithm>
#include <array>
#include <cstdint>
#include <iostream>
#include <numeric>
#include <stdexcept>
#include <string>
#include <vector>

using Word=std::uint64_t;
using Wide=__uint128_t;

std::string decimal(Wide n) {
    if (!n) return "0";
    std::string out;
    while (n) {out+=char('0'+n%10);n/=10;}
    std::reverse(out.begin(),out.end());
    return out;
}
Word powmod(Word a,Word n,Word m) {
    Word z=1;
    while (n) {
        if (n&1) z=Wide(z)*a%m;
        a=Wide(a)*a%m;n>>=1;
    }
    return z;
}
bool prime(Word p) {
    if (p<2) return false;
    for (Word r:{2,3,5,7,11,13,17,19,23,29,31,37}) {
        if (p%r==0) return p==r;
    }
    Word d=p-1,s=0;
    while (!(d&1)) {d>>=1;++s;}
    for (Word a:{2,325,9375,28178,450775,9780504,1795265022}) {
        if (a%p==0) continue;
        Word z=powmod(a%p,d,p);
        if (z==1 || z==p-1) continue;
        bool passed=false;
        for (Word j=1;j<s;++j) {
            z=Wide(z)*z%p;
            if (z==p-1) {passed=true;break;}
        }
        if (!passed) return false;
    }
    return true;
}
struct Count {
    Word integer_single=0,exact_single=0,integer_power=0,exact_power=0;
};

void certify(Word D,Word s,Word sig,Word q,Word power,Word exponent,Count& count) {
    if(q<5 || q%4!=1 || q==5 || std::gcd(s,q)!=1 || !prime(q)) return;
    const Wide M=Wide(s)*s,A=M*power;
    const Wide whole=Wide(sig)*((Wide(power)*q-1)/(q-1));
    if(2*A-whole!=D) throw std::runtime_error("incorrect deficiency");
    if(exponent==1) ++count.exact_single; else ++count.exact_power;
    const Word E=D==24?18:30;
    const Wide numerator=D==24?A-15:A-7;
    const Word slope=D==24?6:2;
    if(numerator%slope) throw std::runtime_error("nonintegral terminal");
    std::cout<<"core "<<E<<' '<<D<<' '<<s<<' '<<sig<<' '<<q<<' '<<exponent<<' '
             <<decimal(A)<<' '<<decimal(whole)<<' '<<decimal(numerator/slope)<<'\n';
}

void test(Word s,Word M,Word sig,Word D,Count& count) {
    const Word delta=2*M-sig;
    const Word numerator=sig+D;
    if (numerator%delta==0) {
        const Word q=numerator/delta;
        ++count.integer_single;
        certify(D,s,sig,q,q,1,count);
    }
    const Word q=2*M/delta,remainder=2*M%delta;
    if (q<5 || q%4!=1 || q==5 || q>10000 || !remainder ||
        Wide(q)*q*q*q*q>sig || Wide(D)*(q-1)>=sig) return;
    const Word top=sig-D*(q-1);
    if(top%remainder) return;
    Word work=top/remainder,exponent=0;
    const Word power=work;
    while(work && work%q==0) {work/=q;++exponent;}
    if(work!=1 || exponent<5 || exponent%4!=1) return;
    ++count.integer_power;
    certify(D,s,sig,q,power,exponent,count);
}

int main(int argc,char** argv) {
    if(argc!=3) return 2;
    const Word lo=std::stoull(argv[1]),hi=std::stoull(argv[2]);
    if(hi<=lo || hi>1000000000 || lo>hi) return 2;
    Word root=1;
    while((root+1)*(root+1)<=hi) ++root;
    std::vector<bool> composite(root+1);
    std::vector<Word> primes;
    for(Word p=2;p<=root;++p) if(!composite[p]) {
        if(p>5) primes.push_back(p);
        for(Word n=p*p;n<=root;n+=p) composite[n]=true;
    }
    constexpr Word block=262144;
    const Word first=lo<3?0:(lo-3)/6+1, end=hi<3?0:(hi-3)/6+1;
    Word eligible=0,deficient=0;
    std::array<Count,2> counts{};
    for(Word start=first;start<end;start+=block) {
        const Word len=std::min(block,end-start);
        std::vector<Word> rem(len);
        std::vector<Wide> sig(len,1);
        for(Word j=0;j<len;++j) {
            Word s=6*(start+j)+3;
            if(s%5==0) continue;
            ++eligible;
            do {s/=3;sig[j]=9*sig[j]+4;} while(s%3==0);
            rem[j]=s;
        }
        for(Word p:primes) {
            const Word r=(p-1)/2;
            const Word at=(r+p-start%p)%p;
            for(Word j=at;j<len;j+=p) if(rem[j] && rem[j]%p==0) {
                Wide part=1;
                do {rem[j]/=p;part=Wide(p)*p*part+p+1;} while(rem[j]%p==0);
                sig[j]*=part;
            }
        }
        for(Word j=0;j<len;++j) if(rem[j]) {
            const Word p=rem[j],s=6*(start+j)+3,M=s*s;
            if(p>1) sig[j]*=Wide(p)*p+p+1;
            if(sig[j]>=2*Wide(M)) continue;
            ++deficient;
            test(s,M,Word(sig[j]),24,counts[0]);
            test(s,M,Word(sig[j]),8,counts[1]);
        }
    }
    std::cout<<"interval "<<lo<<' '<<hi<<" eligible "<<eligible<<" deficient "<<deficient<<'\n';
    for(unsigned i=0;i<2;++i) {
        const auto& c=counts[i];
        std::cout<<"curve "<<(i==0?18:30)<<" integral_single "<<c.integer_single<<" prime_single "<<c.exact_single
                 <<" integral_higher "<<c.integer_power<<" prime_higher "<<c.exact_power<<'\n';
    }
}
