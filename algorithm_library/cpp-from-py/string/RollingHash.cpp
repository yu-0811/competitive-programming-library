#include <bits/stdc++.h>
using namespace std;

struct RollingHash {
    using T = long long;
    T base, mod;
    vector<T> hash, base_pow{1};
    explicit RollingHash(const string& s, T base = 1237, T mod = (1LL << 61) - 1)
        : base(base), mod(mod) {
        init(s);
    }
    T reduce(__int128_t x) const {
        x %= mod;
        return x < 0 ? x + mod : x;
    }
    void init(const string& s) {
        while (base_pow.size() <= s.size())
            base_pow.push_back(reduce(__int128_t(base_pow.back()) * base));
        hash.assign(s.size() + 1, 0);
        for (size_t i = 0; i < s.size(); i++)
            hash[i + 1] = reduce(__int128_t(hash[i]) * base + (unsigned char)s[i] - 'a' + 1);
    }
    T get_hash(int l, int r) const {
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
