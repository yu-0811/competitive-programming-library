#ifndef CPP_FROM_PY_BARRETT
#define CPP_FROM_PY_BARRETT
#include <cstdint>

// 同じ正の法で繰り返し 64 ビットの非負整数の剰余を取る。
struct Barrett {
    uint64_t mod, reciprocal;
    explicit Barrett(uint64_t mod) : mod(mod), reciprocal(UINT64_MAX / mod) {}
    uint64_t reduce(uint64_t x) const {
        // 2^64 / mod を高々 1 だけ小さく近似するので、商の不足は 1 以下。
        uint64_t q = (__uint128_t(x) * reciprocal) >> 64;
        uint64_t r = x - q * mod;
        return r >= mod ? r - mod : r;
    }
};
#endif
