#define main earlier_grouped_main
#pragma GCC diagnostic push
#pragma GCC diagnostic ignored "-Wreturn-type"
#include "../../erdos470-coprime-to-six/grouped_replay.cpp"
#pragma GCC diagnostic pop
#undef main

int main(int argc, char** argv) {
    if (argc!=9) return 1;
    GroupSearch g;
    for (int i=1;i<=6;++i) g.ps.push_back(std::stoul(argv[i]));
    U lo=std::stoul(argv[7]), hi=std::stoul(argv[8]);
    if (lo <= g.ps.back() || lo%2==0 || hi%2==0 || lo>hi) return 2;
    assert(g.ps.size()==6 && g.ps[3]>=19);
    assert(power(19,4)<2*power(18,4));
    std::vector<unsigned> exponents(7,1);
    g.range(exponents,127,lo,hi);
    std::cout << "range " << lo << " " << hi << " boxes " << g.counts.boxes
              << " certified intervals " << g.counts.ranges
              << " individual sums " << g.counts.singles << std::endl;
}
