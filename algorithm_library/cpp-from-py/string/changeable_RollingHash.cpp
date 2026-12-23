#include "../data_structure/Segtree.cpp"
// 各節点にハッシュ値と base^区間長を持たせる。
struct changeable_RollingHash {
    using T = long long;
    using Value = pair<T, T>;
    static constexpr uint64_t MOD61 = (1ULL << 61) - 1;
    struct Join {
        T mod;
        bool fast_mod;
        static uint64_t mul_add61(uint64_t a, uint64_t b, uint64_t c) {
            __uint128_t p = static_cast<__uint128_t>(a) * b + c;
            uint64_t t = static_cast<uint64_t>(p >> 61) + static_cast<uint64_t>(p & MOD61);
            return t >= MOD61 ? t - MOD61 : t;
        }
        Value operator()(Value a, Value b) const {
            if (fast_mod) {
                return {static_cast<T>(mul_add61(a.first, b.second, b.first)),
                        static_cast<T>(mul_add61(a.second, b.second, 0))};
            }
            return {(__int128_t(a.first) * b.second + b.first) % mod,
                    __int128_t(a.second) * b.second % mod};
        }
    };
    T base, mod;
    segtree<Value, Join> seg;
    Value encode(unsigned char c) const {
        T v = (int(c) - 'a' + 1) % mod;
        return {v < 0 ? v + mod : v, base};
    }
    vector<Value> initial(const string& s) const {
        vector<Value> v;
        v.reserve(s.size());
        for (auto c : s)
            v.push_back(encode(c));
        return v;
    }
    explicit changeable_RollingHash(const string& s, T base = 1237, T mod = (1LL << 61) - 1)
        : base((base % mod + mod) % mod),
          mod(mod),
          seg(initial(s), Join{mod, mod == static_cast<T>(MOD61)}, {0, 1}) {}
    void change(int x, char c) { seg.set(x, encode(c)); }
    T get_hash(int l, int r) const { return seg.prod(l, r).first; }
};
