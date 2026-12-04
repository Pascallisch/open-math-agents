#pragma once
// Exact subset sums of all proper divisors as disjoint closed intervals.
// Input rows: N, checked excess, deficient core, count, sorted fresh primes.
#include <algorithm>
#include <cstdint>
#include <iostream>
#include <utility>
#include <vector>

using Z = std::int64_t;
using Span = std::pair<Z,Z>;

std::vector<Z> divisors(Z n) {
    std::vector<Z> out;
    for (Z d=1;d*d<=n;++d) {
        if(n%d!=0) continue;
        out.push_back(d);
        if(d*d!=n) out.push_back(n/d);
    }
    return out;
}

void add_divisor(std::vector<Span>& current, std::vector<Span>& next, Z weight) {
    next.clear();
    std::size_t i=0,j=0;
    while(i<current.size() || j<current.size()) {
        Span s;
        if(j==current.size() || (i<current.size() && current[i].first<=current[j].first+weight)) {
            s=current[i++];
        } else {
            s=current[j++];
            s.first+=weight;
            s.second+=weight;
        }
        if(!next.empty() && next.back().second+1>=s.first)
            next.back().second=std::max(next.back().second,s.second);
        else next.push_back(s);
    }
    current.swap(next);
}
