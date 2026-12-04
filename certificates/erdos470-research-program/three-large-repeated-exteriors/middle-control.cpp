#define main original_middle_scan
#include "product.cpp"
#undef main
int main() {
    Counts c;
    solve(2999,4998,27970,7,3,6,c);
    if(c.close!=1 || c.hits!=1)return 1;
    return 0;
}
