#include <bits/stdc++.h>
using namespace std;

// 非負の整数を各 22 ビット、合計 66 ビットに詰める。
__uint128_t to_hash(unsigned x, unsigned y, unsigned z) {
    assert((x | y | z) < (1u << 22));
    return (__uint128_t(x) << 44) | (__uint128_t(y) << 22) | z;
}
tuple<int, int, int> rev(__uint128_t h) {
    constexpr int mask = (1 << 22) - 1;
    return {int(h >> 44) & mask, int(h >> 22) & mask, int(h) & mask};
}
