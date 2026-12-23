---
data:
  _extendedDependsOn:
  - icon: ':warning:'
    path: algorithm_library/cpp-from-py/data_structure/BIT.cpp
    title: algorithm_library/cpp-from-py/data_structure/BIT.cpp
  - icon: ':warning:'
    path: algorithm_library/cpp-from-py/techniques/TupleSort.cpp
    title: algorithm_library/cpp-from-py/techniques/TupleSort.cpp
  _extendedRequiredBy: []
  _extendedVerifiedWith: []
  _isVerificationFailed: false
  _pathExtension: cpp
  _verificationStatusIcon: ':warning:'
  attributes:
    links:
    - https://judge.yosupo.jp/problem/rectangle_sum
  bundledCode: "#line 1 \"library-checker-submitcode/cpp-from-py/data_structure/rectangle_sum.cpp\"\
    \n// problem: https://judge.yosupo.jp/problem/rectangle_sum\n#line 1 \"algorithm_library/cpp-from-py/techniques/TupleSort.cpp\"\
    \n#include <bits/stdc++.h>\nusing namespace std;\n\n// \u5F8C\u308D\u306E\u6210\
    \u5206\u304B\u3089\u5B89\u5B9A\u30BD\u30FC\u30C8\u3002\u5927\u304D\u306A\u6574\
    \u6570\u5217\u306F 8 \u30D3\u30C3\u30C8\u305A\u3064\u57FA\u6570\u30BD\u30FC\u30C8\
    \u3059\u308B\u3002\ntemplate <size_t I, class T> void tuple_sort_key(vector<T>&\
    \ a, int k) {\n    if (I < size_t(k)) {\n        using K = tuple_element_t<I,\
    \ T>;\n        if constexpr (is_integral_v<K> && !is_same_v<K, bool>) {\n    \
    \        if (a.size() >= 1024) {\n                using U = make_unsigned_t<K>;\n\
    \                vector<T> tmp = a;\n                for (int shift = 0; shift\
    \ < int(sizeof(K) * 8); shift += 8) {\n                    auto digit = [&](const\
    \ T& x) {\n                        U u = get<I>(x);\n                        if\
    \ constexpr (is_signed_v<K>) u ^= U(1) << (sizeof(K) * 8 - 1);\n             \
    \           return (u >> shift) & 255;\n                    };\n             \
    \       array<size_t, 256> pos{};\n                    for (auto& x : a)\n   \
    \                     ++pos[digit(x)];\n                    size_t s = 0;\n  \
    \                  for (auto& count : pos) {\n                        size_t c\
    \ = count;\n                        count = s;\n                        s += c;\n\
    \                    }\n                    for (auto& x : a)\n              \
    \          tmp[pos[digit(x)]++] = move(x);\n                    a.swap(tmp);\n\
    \                }\n                if constexpr (I > 0) tuple_sort_key<I - 1>(a,\
    \ k);\n                return;\n            }\n        }\n        stable_sort(a.begin(),\
    \ a.end(),\n                    [](const T& x, const T& y) { return get<I>(x)\
    \ < get<I>(y); });\n    }\n    if constexpr (I > 0) tuple_sort_key<I - 1>(a, k);\n\
    }\ntemplate <class T> vector<T>& tuple_sort(vector<T>& a, int k = tuple_size_v<T>)\
    \ {\n    assert(1 <= k && k <= int(tuple_size_v<T>));\n    tuple_sort_key<tuple_size_v<T>\
    \ - 1>(a, k);\n    return a;\n}\n#line 1 \"algorithm_library/cpp-from-py/data_structure/BIT.cpp\"\
    \n\n\n#line 4 \"algorithm_library/cpp-from-py/data_structure/BIT.cpp\"\nusing\
    \ namespace std;\n\n// \u3059\u3079\u3066 0-index\u3001\u534A\u958B\u533A\u9593\
    \ [l, r)\u3002\nstruct RangeAddBIT {\n    int n;\n    vector<long long> b0, b1;\n\
    \    explicit RangeAddBIT(int n) : n(n), b0(n), b1(n) {}\n    explicit RangeAddBIT(const\
    \ vector<long long>& a) : RangeAddBIT(a.size()) {\n        for (int i = 0; i <\
    \ n; i++) {\n            long long d = a[i] - (i ? a[i - 1] : 0);\n          \
    \  b0[i] -= i * d;\n            b1[i] += d;\n            int j = i | (i + 1);\n\
    \            if (j < n) {\n                b0[j] += b0[i];\n                b1[j]\
    \ += b1[i];\n            }\n        }\n    }\n    void rangeadd(int l, int r,\
    \ long long x) {\n        assert(0 <= l && l <= r && r <= n);\n        for (int\
    \ i = l; i < n; i |= i + 1) {\n            b0[i] -= l * x;\n            b1[i]\
    \ += x;\n        }\n        for (int i = r; i < n; i |= i + 1) {\n           \
    \ b0[i] += r * x;\n            b1[i] -= x;\n        }\n    }\n    long long prefix(int\
    \ r) const {\n        long long a = 0, b = 0;\n        for (int i = r; i; i &=\
    \ i - 1) {\n            a += b0[i - 1];\n            b += b1[i - 1];\n       \
    \ }\n        return a + b * r;\n    }\n    long long sum(int l, int r) const {\
    \ return prefix(r) - prefix(l); }\n    // \u975E\u8CA0\u5217\u3067\u7D2F\u7A4D\
    \u548C\u304C w \u4EE5\u4E0A\u306B\u306A\u308B\u6700\u521D\u306E\u6DFB\u5B57\u3002\
    \u898B\u3064\u304B\u3089\u306A\u3051\u308C\u3070 n\u3002\n    int lower_bound(long\
    \ long w) const {\n        int p = 0;\n        long long a = 0, b = 0;\n     \
    \   for (int step = n ? 1 << (31 - __builtin_clz(n)) : 0; step; step >>= 1) {\n\
    \            int i = p + step;\n            if (i <= n && a + b0[i - 1] + (b +\
    \ b1[i - 1]) * i < w) {\n                p = i;\n                a += b0[i - 1];\n\
    \                b += b1[i - 1];\n            }\n        }\n        return p;\n\
    \    }\n};\n\ntemplate <bool Xor> struct Fenwick {\n    int n;\n    vector<long\
    \ long> d;\n    static long long combine(long long a, long long b) { return Xor\
    \ ? a ^ b : a + b; }\n    static long long diff(long long a, long long b) { return\
    \ Xor ? a ^ b : a - b; }\n    explicit Fenwick(int n) : n(n), d(n) {}\n    explicit\
    \ Fenwick(vector<long long> a) : n(a.size()), d(move(a)) {\n        for (int i\
    \ = 0; i < n; i++) {\n            int j = i | (i + 1);\n            if (j < n)\
    \ d[j] = combine(d[j], d[i]);\n        }\n    }\n    void add(int p, long long\
    \ x) {\n        assert(0 <= p && p < n);\n        for (; p < n; p |= p + 1)\n\
    \            d[p] = combine(d[p], x);\n    }\n    long long prod0(int r) const\
    \ {\n        long long x = 0;\n        for (; r; r &= r - 1)\n            x =\
    \ combine(x, d[r - 1]);\n        return x;\n    }\n    long long prod(int l, int\
    \ r) const {\n        assert(0 <= l && l <= r && r <= n);\n        return diff(prod0(r),\
    \ prod0(l));\n    }\n    long long get(int p) const { return prod(p, p + 1); }\n\
    \    void set(int p, long long x) { add(p, diff(x, get(p))); }\n};\nusing BIT\
    \ = Fenwick<false>;\nusing XorBIT = Fenwick<true>;\n\n// MinBIT \u306F\u6E1B\u5C11\
    \u3001MaxBIT \u306F\u5897\u52A0\u306E\u307F\u3002\u4E21\u5411\u304D\u306E\u6728\
    \u3067\u4EFB\u610F\u533A\u9593\u306E\u6975\u5024\u3092\u6C42\u3081\u308B\u3002\
    \ntemplate <bool Max> struct ExtremeBIT {\n    static constexpr long long e =\
    \ Max ? -1000000000000000000LL : 1000000000000000000LL;\n    static long long\
    \ op(long long a, long long b) { return Max ? max(a, b) : min(a, b); }\n    int\
    \ n;\n    vector<long long> a, b0, b1;\n    explicit ExtremeBIT(vector<long long>\
    \ v) : n(v.size()), a(move(v)), b0(n + 1, e), b1(n + 1, e) {\n        for (int\
    \ i = 1; i <= n; i++) {\n            b0[i] = op(b0[i], a[i - 1]);\n          \
    \  int j = i + (i & -i);\n            if (j <= n) b0[j] = op(b0[j], b0[i]);\n\
    \        }\n        for (int i = n; i; i--) {\n            b1[i] = op(b1[i], a[i\
    \ - 1]);\n            int j = i & (i - 1);\n            b1[j] = op(b1[j], b1[i]);\n\
    \        }\n    }\n    void set(int p, long long x) {\n        assert(0 <= p &&\
    \ p < n && op(a[p], x) == x);\n        a[p] = x;\n        for (int i = p + 1;\
    \ i <= n && op(b0[i], x) != b0[i]; i += i & -i)\n            b0[i] = x;\n    \
    \    for (int i = p + 1; i && op(b1[i], x) != b1[i]; i &= i - 1)\n           \
    \ b1[i] = x;\n    }\n    long long get(int p) const { return a[p]; }\n    long\
    \ long prod(int l, int r) const {\n        assert(0 <= l && l <= r && r <= n);\n\
    \        if (l == r) return e;\n        long long res = e;\n        ++l;\n   \
    \     while (l + (l & -l) <= r) {\n            res = op(res, b1[l]);\n       \
    \     l += l & -l;\n        }\n        while (l < r) {\n            res = op(res,\
    \ b0[r]);\n            r &= r - 1;\n        }\n        return op(res, a[l - 1]);\n\
    \    }\n    long long prod0(int r) const { return prod(0, r); }\n};\nusing MinBIT\
    \ = ExtremeBIT<false>;\nusing MaxBIT = ExtremeBIT<true>;\n\n#line 4 \"library-checker-submitcode/cpp-from-py/data_structure/rectangle_sum.cpp\"\
    \n\nint main() {\n    ios::sync_with_stdio(false);\n    cin.tie(nullptr);\n\n\
    \    int n, q;\n    cin >> n >> q;\n    vector<tuple<int, int, int, int, int,\
    \ int>> events;\n    events.reserve(n + 2 * q);\n    vector<int> ys;\n    ys.reserve(n);\n\
    \    for (int i = 0; i < n; i++) {\n        int x, y, w;\n        cin >> x >>\
    \ y >> w;\n        ys.push_back(y);\n        events.emplace_back(x, 1, y, w, 0,\
    \ 0);\n    }\n    sort(ys.begin(), ys.end());\n    ys.erase(unique(ys.begin(),\
    \ ys.end()), ys.end());\n    for (int i = 0; i < q; i++) {\n        int l, d,\
    \ r, u;\n        cin >> l >> d >> r >> u;\n        int a = lower_bound(ys.begin(),\
    \ ys.end(), d) - ys.begin();\n        int b = lower_bound(ys.begin(), ys.end(),\
    \ u) - ys.begin();\n        events.emplace_back(l, 0, a, b, i, -1);\n        events.emplace_back(r,\
    \ 0, a, b, i, 1);\n    }\n\n    // x \u304C\u540C\u3058\u306A\u3089\u70B9\u306E\
    \u8FFD\u52A0\u3088\u308A\u5148\u306B\u533A\u9593\u548C\u3092\u6C42\u3081\u3001\
    x \u672A\u6E80\u306E\u70B9\u3060\u3051\u3092\u6570\u3048\u308B\u3002\n    BIT\
    \ bit(ys.size());\n    vector<long long> ans(q, 0);\n    for (const auto& [_,\
    \ kind, v0, v1, v2, v3] : tuple_sort(events, 2)) {\n        if (kind) {\n    \
    \        int idx = lower_bound(ys.begin(), ys.end(), v0) - ys.begin();\n     \
    \       bit.add(idx, v1);\n        } else {\n            ans[v2] += v3 * bit.prod(v0,\
    \ v1);\n        }\n    }\n    for (int i = 0; i < q; i++) cout << ans[i] << '\\\
    n';\n    return 0;\n}\n"
  code: "// problem: https://judge.yosupo.jp/problem/rectangle_sum\n#include \"algorithm_library/cpp-from-py/techniques/TupleSort.cpp\"\
    \n#include \"algorithm_library/cpp-from-py/data_structure/BIT.cpp\"\n\nint main()\
    \ {\n    ios::sync_with_stdio(false);\n    cin.tie(nullptr);\n\n    int n, q;\n\
    \    cin >> n >> q;\n    vector<tuple<int, int, int, int, int, int>> events;\n\
    \    events.reserve(n + 2 * q);\n    vector<int> ys;\n    ys.reserve(n);\n   \
    \ for (int i = 0; i < n; i++) {\n        int x, y, w;\n        cin >> x >> y >>\
    \ w;\n        ys.push_back(y);\n        events.emplace_back(x, 1, y, w, 0, 0);\n\
    \    }\n    sort(ys.begin(), ys.end());\n    ys.erase(unique(ys.begin(), ys.end()),\
    \ ys.end());\n    for (int i = 0; i < q; i++) {\n        int l, d, r, u;\n   \
    \     cin >> l >> d >> r >> u;\n        int a = lower_bound(ys.begin(), ys.end(),\
    \ d) - ys.begin();\n        int b = lower_bound(ys.begin(), ys.end(), u) - ys.begin();\n\
    \        events.emplace_back(l, 0, a, b, i, -1);\n        events.emplace_back(r,\
    \ 0, a, b, i, 1);\n    }\n\n    // x \u304C\u540C\u3058\u306A\u3089\u70B9\u306E\
    \u8FFD\u52A0\u3088\u308A\u5148\u306B\u533A\u9593\u548C\u3092\u6C42\u3081\u3001\
    x \u672A\u6E80\u306E\u70B9\u3060\u3051\u3092\u6570\u3048\u308B\u3002\n    BIT\
    \ bit(ys.size());\n    vector<long long> ans(q, 0);\n    for (const auto& [_,\
    \ kind, v0, v1, v2, v3] : tuple_sort(events, 2)) {\n        if (kind) {\n    \
    \        int idx = lower_bound(ys.begin(), ys.end(), v0) - ys.begin();\n     \
    \       bit.add(idx, v1);\n        } else {\n            ans[v2] += v3 * bit.prod(v0,\
    \ v1);\n        }\n    }\n    for (int i = 0; i < q; i++) cout << ans[i] << '\\\
    n';\n    return 0;\n}\n"
  dependsOn:
  - algorithm_library/cpp-from-py/techniques/TupleSort.cpp
  - algorithm_library/cpp-from-py/data_structure/BIT.cpp
  isVerificationFile: false
  path: library-checker-submitcode/cpp-from-py/data_structure/rectangle_sum.cpp
  requiredBy: []
  timestamp: '2026-12-23 12:45:38+09:00'
  verificationStatus: LIBRARY_NO_TESTS
  verifiedWith: []
documentation_of: library-checker-submitcode/cpp-from-py/data_structure/rectangle_sum.cpp
layout: document
redirect_from:
- /library/library-checker-submitcode/cpp-from-py/data_structure/rectangle_sum.cpp
- /library/library-checker-submitcode/cpp-from-py/data_structure/rectangle_sum.cpp.html
title: library-checker-submitcode/cpp-from-py/data_structure/rectangle_sum.cpp
---
