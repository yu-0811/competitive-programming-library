#include "../data_structure/Segtree.cpp"
// 各節点にハッシュ値と base^区間長を持たせる。
struct changeable_RollingHash {
    using T = long long;
    using Value = pair<T, T>;
    struct Join {
        T mod;
        Value operator()(Value a, Value b) const {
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
        : base(base), mod(mod), seg(initial(s), Join{mod}, {0, 1}) {}
    void change(int x, char c) { seg.set(x, encode(c)); }
    T get_hash(int l, int r) const { return seg.prod(l, r).first; }
};
