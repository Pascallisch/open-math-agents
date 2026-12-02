// Reconstruct q modulo h, then test the exact deficiency by division.
// This check uses the C++17 standard library and GCC/Clang unsigned __int128.
#include <algorithm>
#include <cmath>
#include <cstdint>
#include <iostream>
#include <numeric>
#include <stdexcept>
#include <string>
#include <vector>

using u64=std::uint64_t;
using u128=unsigned __int128;
constexpr u64 p=105667, a=16588957*p, z=16588800*(p+1), d=a-z;
// F(q)=A*q^2+B*q+z vanishes modulo h for every solution.
constexpr u128 A=u128(a)*z, B=A+z-a;

void require(bool test) {
    if (!test) throw std::runtime_error("Arithmetic check failed");
}

u64 powmod(u64 a, u64 e, u64 n) {
    u64 b=1;
    for (; e; e/=2) {
        if (e%2) b=b*a%n;
        a=a*a%n;
    }
    return b;
}

u64 poly(u64 x,u64 n) {
    u64 y=(u64(A%n)*x+u64(B%n))%n;
    return (y*x+z%n)%n;
}

u64 sqrtprime(u64 v,u64 l) {
    // Tonelli-Shanks for a nonzero quadratic residue at the odd prime l.
    if (l%4==3) return powmod(v,(l+1)/4,l);
    u64 r=l-1, m=0;
    while (r%2==0) {r/=2; ++m;}
    u64 n=2;
    while (powmod(n,(l-1)/2,l)!=l-1) ++n;
    u64 c=powmod(n,r,l), x=powmod(v,(r+1)/2,l), t=powmod(v,r,l);
    while (t!=1) {
        u64 i=0, w=t;
        while (w!=1) {w=w*w%l; ++i;}
        require(i<m);
        u64 b=powmod(c,u64(1)<<(m-i-1),l);
        x=x*b%l;
        c=b*b%l;
        t=t*c%l;
        m=i;
    }
    return x;
}

std::vector<unsigned> prime_roots(u64 l) {
    u64 u=A%l, b=B%l, v=((b*b)%l+l-4*u%l*(z%l)%l)%l;
    if (v && powmod(v,(l-1)/2,l)==l-1) return {};
    u64 w=v?sqrtprime(v,l):0;
    require(w*w%l==v);
    u64 inv=powmod(2*u%l,l-2,l);
    std::vector<unsigned> out{unsigned((l+w-b)*inv%l)};
    if (w) out.push_back(unsigned((2*l-w-b)*inv%l));
    return out;
}

u64 root128(u128 n) {
    u64 r=static_cast<u64>(std::sqrt(static_cast<long double>(n)));
    while (u128(r)*r>n) --r;
    while (u128(r+1)*(r+1)<=n) ++r;
    return r;
}

int main(int argc,char** argv) {
    require(argc==1 || argc==3);
    u64 lo=argc==1?1:std::stoull(argv[1]);
    u64 hi=argc==1?10000000:std::stoull(argv[2]);
    require(1<=lo && lo<=hi && hi<=10000000);
    std::vector<unsigned> spf(hi+1);
    for (unsigned i=2;i<=hi;++i) if (!spf[i]) {
        spf[i]=i;
        for (u64 j=u64(i)*i;j<=hi;j+=i) if (!spf[j]) spf[j]=i;
    }
    std::vector<std::vector<unsigned>> roots(hi+1);
    roots[1]={0};
    u64 admitted=0,residues=0,divisions=0,ordered=0;
    for (u64 h=1;h<=hi;++h) {
        if (h>1) {
            u64 l=spf[h], k=h/l;
            if (A%l==0 || roots[k].empty()) continue;
            if (k==1) roots[h]=prime_roots(l);
            else if (k%l) {
                // CRT for the coprime moduli k and l, writing q=x+k*j.
                if (roots[l].empty()) continue;
                u64 inv=powmod(k%l,l-2,l);
                for (u64 x:roots[k]) for (u64 y:roots[l]) {
                    u64 j=(l+y-(x%l))*inv%l;
                    roots[h].push_back(unsigned(x+k*j));
                }
            } else {
                // F(x+k*j) = F(x)+k*j*F'(x) modulo k*l since l divides k.
                for (u64 x:roots[k]) {
                    u64 w=poly(x,h);
                    require(w%k==0);
                    u64 deriv=(2*(A%l)%l*(x%l)+B%l)%l;
                    if (deriv) {
                        u64 j=(l-w/k)*powmod(deriv,l-2,l)%l;
                        roots[h].push_back(unsigned(x+k*j));
                    } else if (w==0) {
                        for (u64 j=0;j<l;++j) roots[h].push_back(unsigned(x+k*j));
                    }
                }
            }
        }
        if (h<lo || roots[h].empty()) continue;
        ++admitted;
        residues+=roots[h].size();
        // (d*q-z)(d*r-z)=A+d*h. Strict q<r bounds the smaller factor.
        u128 n=A+d*h;
        u64 qmin=z/d+1, qmax=(z+root128(n-1))/d;
        for (u64 v:roots[h]) {
            require(v<h && poly(v,h)==0);
            u64 q=qmin+(h+v-qmin%h)%h;
            // h and q are odd, and q is coprime to z, in particular to 15.
            if (q%2==0) q+=h;
            for (;q<=qmax;q+=2*h) {
                if (q%3==0 || q%5==0) continue;
                ++divisions;
                u64 x=d*q-z;
                if (n%x) continue;
                u128 y=n/x;
                if ((y+z)%d) continue;
                u128 r=(y+z)/d;
                require(r>q && u128(x)*r==u128(z)*(q+1)+h);
                u64 residue=(z%h)*((q+1)%h)%h*(u64((r+1)%h))%h;
                if (residue!=1%h) continue;
                require(u128(z)*(q+1)>h); // Hence the integral s exceeds r.
                ++ordered;
                std::cout<<"ordered completion at h="<<h<<" q="<<q<<std::endl;
            }
        }
    }
    std::cout<<"h="<<lo<<".."<<hi<<" admitted="<<admitted<<" root classes="<<residues
             <<" divisor tests="<<divisions<<" ordered completions="<<ordered<<std::endl;
    for (u64 h=1;h<=std::min<u64>(hi,1000);++h) {
        if (std::gcd(u64(A%h),h)==1) {
            // Compare with direct enumeration, including the empty-root case.
            std::vector<unsigned> brute;
            for (u64 x=0;x<h;++x) if (poly(x,h)==0) brute.push_back(unsigned(x));
            auto proposed=roots[h];
            std::sort(proposed.begin(),proposed.end());
            require(brute==proposed);
        }
    }
    require(ordered==0);
    if (lo==1 && hi==10000000) {
        require(admitted==517769 && residues==1433560 && divisions==1472011980);
    }
}
