#include <bits/stdc++.h>
using namespace std;

struct RollingHash {
    using T = long long;
    static constexpr uint64_t MOD61 = (1ULL << 61) - 1;
    T base, mod;
    bool fast_mod;
    vector<T> hash, base_pow{1};
    explicit RollingHash(const string& s, T base = 1237, T mod = (1LL << 61) - 1)
        : base(base), mod(mod), fast_mod(mod == static_cast<T>(MOD61)) {
        this->base %= this->mod;
        if (this->base < 0) this->base += this->mod;
        init(s);
    }
    static uint64_t mul_add61(uint64_t a, uint64_t b, uint64_t c) {
        __uint128_t p = static_cast<__uint128_t>(a) * b + c;
        uint64_t t = static_cast<uint64_t>(p >> 61) + static_cast<uint64_t>(p & MOD61);
        return t >= MOD61 ? t - MOD61 : t;
    }
    T reduce(__int128_t x) const {
        x %= mod;
        return x < 0 ? x + mod : x;
    }
    void init(const string& s) {
        size_t n = s.size();
        if (base_pow.size() <= n) {
            base_pow.reserve(n + 1);
            if (fast_mod) {
                uint64_t b = static_cast<uint64_t>(base);
                while (base_pow.size() <= n)
                    base_pow.push_back(static_cast<T>(mul_add61(base_pow.back(), b, 0)));
            } else {
                while (base_pow.size() <= n)
                    base_pow.push_back(reduce(__int128_t(base_pow.back()) * base));
            }
        }
        hash.resize(n + 1);
        hash[0] = 0;
        if (fast_mod) {
            uint64_t b = static_cast<uint64_t>(base);
            for (size_t i = 0; i < n; i++) {
                T c = static_cast<T>(static_cast<unsigned char>(s[i])) - 'a' + 1;
                uint64_t uc = c < 0 ? static_cast<uint64_t>(c) + MOD61 : static_cast<uint64_t>(c);
                hash[i + 1] = static_cast<T>(mul_add61(hash[i], b, uc));
            }
        } else {
            for (size_t i = 0; i < n; i++)
                hash[i + 1] = reduce(__int128_t(hash[i]) * base + (unsigned char)s[i] - 'a' + 1);
        }
    }
    T get_hash(int l, int r) const {
        if (fast_mod) {
            uint64_t sub = mul_add61(hash[l], base_pow[r - l], 0);
            uint64_t res = static_cast<uint64_t>(hash[r]) + MOD61 - sub;
            return static_cast<T>(res >= MOD61 ? res - MOD61 : res);
        }
        return reduce(hash[r] - __int128_t(hash[l]) * base_pow[r - l]);
    }
};
// 複数ケースで冪表を再利用する。
inline RollingHash rolling_hash_cache("");
void init(const string& s) {
    rolling_hash_cache.init(s);
}
long long get_hash(int l, int r) {
    return rolling_hash_cache.get_hash(l, r);
}
