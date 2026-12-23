---
data:
  _extendedDependsOn:
  - icon: ':warning:'
    path: algorithm_library/cpp-from-py/data_structure/Segtree.cpp
    title: algorithm_library/cpp-from-py/data_structure/Segtree.cpp
  _extendedRequiredBy: []
  _extendedVerifiedWith: []
  _isVerificationFailed: false
  _pathExtension: cpp
  _verificationStatusIcon: ':warning:'
  attributes:
    links: []
  bundledCode: "#line 1 \"algorithm_library/cpp-from-py/data_structure/Segtree.cpp\"\
    \n#include <bits/stdc++.h>\n#ifndef CPP_FROM_PY_SEGTREE\n#define CPP_FROM_PY_SEGTREE\n\
    using namespace std;\n\nnamespace segtree_detail {\n// \u8449\u306E\u6DFB\u5B57\
    \u3067 l < r\u3002\u6700\u4E0A\u4F4D\u306E\u7570\u306A\u308B\u30D3\u30C3\u30C8\
    \u3067\u533A\u9593\u3092\u4E8C\u5206\u3059\u308B\u3002\n// \u4E21\u5074\u306E\u9577\
    \u3055\u306E\u7ACB\u3063\u305F\u30D3\u30C3\u30C8\u304C\u7BC0\u70B9\u306E\u5E45\
    \u3092\u8868\u3059\u3002\u5DE6\u53F3\u3068\u3082\u5916\u5074\u304B\u3089\u9806\
    \u306B\u5217\u6319\u3059\u308B\u3002\ntemplate <class Left, class Right>\nvoid\
    \ cover(int l, int r, Left left, Right right) {\n    int h = 31 - __builtin_clz(l\
    \ ^ r), mid = (r >> h) << h;\n    for (int w = mid - l; w; w &= w - 1) left((mid\
    \ - w) >> __builtin_ctz(w));\n    for (int w = r - mid; w; w &= w - 1) right(((mid\
    \ + w) >> __builtin_ctz(w)) - 1);\n}\n}  // namespace segtree_detail\n\n// 0-index\u3001\
    \u534A\u958B\u533A\u9593 [l,r)\u3002check(e) \u306F\u771F\u3067\u5358\u8ABF\u3068\
    \u3059\u308B\u3002\ntemplate <class T, class Op> struct segtree {\n    int n,\
    \ z = 1;\n    Op op;\n    T e;\n    vector<T> d;\n    segtree(const vector<T>&\
    \ v, Op op, T e) : n(v.size()), op(op), e(e) {\n        while (z < n)\n      \
    \      z *= 2;\n        d.assign(2 * z, e);\n        copy(v.begin(), v.end(),\
    \ d.begin() + z);\n        for (int i = z - 1; i; i--)\n            pull(i);\n\
    \    }\n    void pull(int i) { d[i] = op(d[2 * i], d[2 * i + 1]); }\n    void\
    \ set(int p, T x) {\n        assert(0 <= p && p < n);\n        p += z;\n     \
    \   d[p] = x;\n        while (p > 1)\n            pull(p >>= 1);\n    }\n    T\
    \ get(int p) const {\n        assert(0 <= p && p < n);\n        return d[z + p];\n\
    \    }\n    void add(int p, T x) { set(p, get(p) + x); }\n    T prod(int l, int\
    \ r) const {\n        assert(0 <= l && l <= r && r <= n);\n        if (l == r)\
    \ return e;\n        if (l == 0 && r == n) return all_prod();\n        T a = e,\
    \ b = e;\n        segtree_detail::cover(l + z, r + z, [&](int i) { a = op(a, d[i]);\
    \ },\n                              [&](int i) { b = op(d[i], b); });\n      \
    \  return op(a, b);\n    }\n    T all_prod() const { return d[1]; }\n    template\
    \ <class Check> int max_right(int l, Check check) const {\n        assert(0 <=\
    \ l && l <= n && check(e));\n        if (l == n) return n;\n        T acc = e;\n\
    \        l += z;\n        do {\n            while (!(l & 1))\n               \
    \ l /= 2;\n            T next = op(acc, d[l]);\n            if (!check(next))\
    \ {\n                while (l < z) {\n                    l *= 2;\n          \
    \          next = op(acc, d[l]);\n                    if (check(next)) {\n   \
    \                     acc = next;\n                        ++l;\n            \
    \        }\n                }\n                return l - z;\n            }\n\
    \            acc = next;\n            ++l;\n        } while ((l & -l) != l);\n\
    \        return n;\n    }\n    template <class Check> int min_left(int r, Check\
    \ check) const {\n        assert(0 <= r && r <= n && check(e));\n        if (!r)\
    \ return 0;\n        T acc = e;\n        r += z;\n        do {\n            --r;\n\
    \            while (r > 1 && (r & 1))\n                r /= 2;\n            T\
    \ next = op(d[r], acc);\n            if (!check(next)) {\n                while\
    \ (r < z) {\n                    r = 2 * r + 1;\n                    next = op(d[r],\
    \ acc);\n                    if (check(next)) {\n                        acc =\
    \ next;\n                        --r;\n                    }\n               \
    \ }\n                return r + 1 - z;\n            }\n            acc = next;\n\
    \        } while ((r & -r) != r);\n        return 0;\n    }\n};\n#endif\n#line\
    \ 2 \"algorithm_library/cpp-from-py/string/changeable_RollingHash.cpp\"\n// \u5404\
    \u7BC0\u70B9\u306B\u30CF\u30C3\u30B7\u30E5\u5024\u3068 base^\u533A\u9593\u9577\
    \u3092\u6301\u305F\u305B\u308B\u3002\nstruct changeable_RollingHash {\n    using\
    \ T = long long;\n    using Value = pair<T, T>;\n    static constexpr uint64_t\
    \ MOD61 = (1ULL << 61) - 1;\n    struct Join {\n        T mod;\n        bool fast_mod;\n\
    \        static uint64_t mul_add61(uint64_t a, uint64_t b, uint64_t c) {\n   \
    \         __uint128_t p = static_cast<__uint128_t>(a) * b + c;\n            uint64_t\
    \ t = static_cast<uint64_t>(p >> 61) + static_cast<uint64_t>(p & MOD61);\n   \
    \         return t >= MOD61 ? t - MOD61 : t;\n        }\n        Value operator()(Value\
    \ a, Value b) const {\n            if (fast_mod) {\n                return {static_cast<T>(mul_add61(a.first,\
    \ b.second, b.first)),\n                        static_cast<T>(mul_add61(a.second,\
    \ b.second, 0))};\n            }\n            return {(__int128_t(a.first) * b.second\
    \ + b.first) % mod,\n                    __int128_t(a.second) * b.second % mod};\n\
    \        }\n    };\n    T base, mod;\n    segtree<Value, Join> seg;\n    Value\
    \ encode(unsigned char c) const {\n        T v = (int(c) - 'a' + 1) % mod;\n \
    \       return {v < 0 ? v + mod : v, base};\n    }\n    vector<Value> initial(const\
    \ string& s) const {\n        vector<Value> v;\n        v.reserve(s.size());\n\
    \        for (auto c : s)\n            v.push_back(encode(c));\n        return\
    \ v;\n    }\n    explicit changeable_RollingHash(const string& s, T base = 1237,\
    \ T mod = (1LL << 61) - 1)\n        : base((base % mod + mod) % mod),\n      \
    \    mod(mod),\n          seg(initial(s), Join{mod, mod == static_cast<T>(MOD61)},\
    \ {0, 1}) {}\n    void change(int x, char c) { seg.set(x, encode(c)); }\n    T\
    \ get_hash(int l, int r) const { return seg.prod(l, r).first; }\n};\n"
  code: "#include \"../data_structure/Segtree.cpp\"\n// \u5404\u7BC0\u70B9\u306B\u30CF\
    \u30C3\u30B7\u30E5\u5024\u3068 base^\u533A\u9593\u9577\u3092\u6301\u305F\u305B\
    \u308B\u3002\nstruct changeable_RollingHash {\n    using T = long long;\n    using\
    \ Value = pair<T, T>;\n    static constexpr uint64_t MOD61 = (1ULL << 61) - 1;\n\
    \    struct Join {\n        T mod;\n        bool fast_mod;\n        static uint64_t\
    \ mul_add61(uint64_t a, uint64_t b, uint64_t c) {\n            __uint128_t p =\
    \ static_cast<__uint128_t>(a) * b + c;\n            uint64_t t = static_cast<uint64_t>(p\
    \ >> 61) + static_cast<uint64_t>(p & MOD61);\n            return t >= MOD61 ?\
    \ t - MOD61 : t;\n        }\n        Value operator()(Value a, Value b) const\
    \ {\n            if (fast_mod) {\n                return {static_cast<T>(mul_add61(a.first,\
    \ b.second, b.first)),\n                        static_cast<T>(mul_add61(a.second,\
    \ b.second, 0))};\n            }\n            return {(__int128_t(a.first) * b.second\
    \ + b.first) % mod,\n                    __int128_t(a.second) * b.second % mod};\n\
    \        }\n    };\n    T base, mod;\n    segtree<Value, Join> seg;\n    Value\
    \ encode(unsigned char c) const {\n        T v = (int(c) - 'a' + 1) % mod;\n \
    \       return {v < 0 ? v + mod : v, base};\n    }\n    vector<Value> initial(const\
    \ string& s) const {\n        vector<Value> v;\n        v.reserve(s.size());\n\
    \        for (auto c : s)\n            v.push_back(encode(c));\n        return\
    \ v;\n    }\n    explicit changeable_RollingHash(const string& s, T base = 1237,\
    \ T mod = (1LL << 61) - 1)\n        : base((base % mod + mod) % mod),\n      \
    \    mod(mod),\n          seg(initial(s), Join{mod, mod == static_cast<T>(MOD61)},\
    \ {0, 1}) {}\n    void change(int x, char c) { seg.set(x, encode(c)); }\n    T\
    \ get_hash(int l, int r) const { return seg.prod(l, r).first; }\n};\n"
  dependsOn:
  - algorithm_library/cpp-from-py/data_structure/Segtree.cpp
  isVerificationFile: false
  path: algorithm_library/cpp-from-py/string/changeable_RollingHash.cpp
  requiredBy: []
  timestamp: '2026-12-23 15:38:29+09:00'
  verificationStatus: LIBRARY_NO_TESTS
  verifiedWith: []
documentation_of: algorithm_library/cpp-from-py/string/changeable_RollingHash.cpp
layout: document
redirect_from:
- /library/algorithm_library/cpp-from-py/string/changeable_RollingHash.cpp
- /library/algorithm_library/cpp-from-py/string/changeable_RollingHash.cpp.html
title: algorithm_library/cpp-from-py/string/changeable_RollingHash.cpp
---
