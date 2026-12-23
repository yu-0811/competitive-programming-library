---
data:
  _extendedDependsOn:
  - icon: ':warning:'
    path: algorithm_library/cpp-from-py/data_structure/BIT.cpp
    title: algorithm_library/cpp-from-py/data_structure/BIT.cpp
  - icon: ':warning:'
    path: algorithm_library/cpp-from-py/graph/EulerTourOrder.cpp
    title: algorithm_library/cpp-from-py/graph/EulerTourOrder.cpp
  _extendedRequiredBy: []
  _extendedVerifiedWith: []
  _isVerificationFailed: false
  _pathExtension: cpp
  _verificationStatusIcon: ':warning:'
  attributes:
    links:
    - https://judge.yosupo.jp/problem/vertex_add_subtree_sum
  bundledCode: "#line 1 \"library-checker-submitcode/cpp-from-py/graph/vertex_add_subtree_sum_euler_tour.cpp\"\
    \n// problem: https://judge.yosupo.jp/problem/vertex_add_subtree_sum\n#line 1\
    \ \"algorithm_library/cpp-from-py/graph/EulerTourOrder.cpp\"\n#include <bits/stdc++.h>\n\
    using namespace std;\n\n// \u90E8\u5206\u6728 v \u306F\u884C\u304D\u304C\u3051\
    \u9806\u306E [tin[v],tout[v])\u3002\ntuple<vector<int>, vector<int>, vector<int>>\
    \ euler_tour(const vector<vector<int>>& g, int r = 0) {\n    vector<int> tin(g.size(),\
    \ -1), tout(g.size(), -1), ord, st{r};\n    while (!st.empty()) {\n        int\
    \ v = st.back();\n        st.pop_back();\n        if (v < 0) {\n            tout[~v]\
    \ = ord.size();\n            continue;\n        }\n        tin[v] = ord.size();\n\
    \        ord.push_back(v);\n        st.push_back(~v);\n        for (int u : g[v])\n\
    \            if (tin[u] < 0) st.push_back(u);\n    }\n    return {move(tin), move(tout),\
    \ move(ord)};\n}\n#line 1 \"algorithm_library/cpp-from-py/data_structure/BIT.cpp\"\
    \n\n\n#line 4 \"algorithm_library/cpp-from-py/data_structure/BIT.cpp\"\nusing\
    \ namespace std;\n\n// \u3059\u3079\u3066 0-index\u3001\u534A\u958B\u533A\u9593\
    \ [l, r)\u3002\nstruct RangeAddBIT {\n    int n;\n    // b0, b1 \u3092\u96A3\u63A5\
    \u914D\u7F6E\u3057\u3066\u540C\u3058\u6DFB\u5B57\u306E\u53C2\u7167\u3092 1 \u30AD\
    \u30E3\u30C3\u30B7\u30E5\u30E9\u30A4\u30F3\u306B\u307E\u3068\u3081\u308B\u3002\
    \n    vector<pair<long long, long long>> b;\n    explicit RangeAddBIT(int n) :\
    \ n(n), b(n) {}\n    explicit RangeAddBIT(const vector<long long>& a) : RangeAddBIT(a.size())\
    \ {\n        for (int i = 0; i < n; i++) {\n            long long d = a[i] - (i\
    \ ? a[i - 1] : 0);\n            b[i].first -= i * d;\n            b[i].second\
    \ += d;\n            int j = i | (i + 1);\n            if (j < n) {\n        \
    \        b[j].first += b[i].first;\n                b[j].second += b[i].second;\n\
    \            }\n        }\n    }\n    void rangeadd(int l, int r, long long x)\
    \ {\n        assert(0 <= l && l <= r && r <= n);\n        long long lx = l * x,\
    \ rx = r * x;\n        for (int i = l; i < n; i |= i + 1) {\n            b[i].first\
    \ -= lx;\n            b[i].second += x;\n        }\n        for (int i = r; i\
    \ < n; i |= i + 1) {\n            b[i].first += rx;\n            b[i].second -=\
    \ x;\n        }\n    }\n    long long prefix(int r) const {\n        long long\
    \ s0 = 0, s1 = 0;\n        for (int i = r; i; i &= i - 1) {\n            s0 +=\
    \ b[i - 1].first;\n            s1 += b[i - 1].second;\n        }\n        return\
    \ s0 + s1 * r;\n    }\n    long long sum(int l, int r) const { return prefix(r)\
    \ - prefix(l); }\n    // \u975E\u8CA0\u5217\u3067\u7D2F\u7A4D\u548C\u304C w \u4EE5\
    \u4E0A\u306B\u306A\u308B\u6700\u521D\u306E\u6DFB\u5B57\u3002\u898B\u3064\u304B\
    \u3089\u306A\u3051\u308C\u3070 n\u3002\n    int lower_bound(long long w) const\
    \ {\n        if (w <= 0) return 0;\n        int p = 0;\n        long long s0 =\
    \ 0, s1 = 0;\n        for (int step = n ? 1 << (31 - __builtin_clz(n)) : 0; step;\
    \ step >>= 1) {\n            int i = p + step;\n            if (i <= n) {\n  \
    \              long long t0 = s0 + b[i - 1].first, t1 = s1 + b[i - 1].second;\n\
    \                if (t0 + t1 * i < w) {\n                    p = i;\n        \
    \            s0 = t0;\n                    s1 = t1;\n                }\n     \
    \       }\n        }\n        return p;\n    }\n};\n\ntemplate <bool Xor> struct\
    \ Fenwick {\n    int n;\n    vector<long long> d;\n    static long long combine(long\
    \ long a, long long b) { return Xor ? a ^ b : a + b; }\n    static long long diff(long\
    \ long a, long long b) { return Xor ? a ^ b : a - b; }\n    explicit Fenwick(int\
    \ n) : n(n), d(n) {}\n    explicit Fenwick(vector<long long> a) : n(a.size()),\
    \ d(move(a)) {\n        for (int i = 0; i < n; i++) {\n            int j = i |\
    \ (i + 1);\n            if (j < n) d[j] = combine(d[j], d[i]);\n        }\n  \
    \  }\n    void add(int p, long long x) {\n        assert(0 <= p && p < n);\n \
    \       for (; p < n; p |= p + 1)\n            d[p] = combine(d[p], x);\n    }\n\
    \    long long prod0(int r) const {\n        long long x = 0;\n        for (;\
    \ r; r &= r - 1)\n            x = combine(x, d[r - 1]);\n        return x;\n \
    \   }\n    long long prod(int l, int r) const {\n        assert(0 <= l && l <=\
    \ r && r <= n);\n        return diff(prod0(r), prod0(l));\n    }\n    long long\
    \ get(int p) const { return prod(p, p + 1); }\n    void set(int p, long long x)\
    \ { add(p, diff(x, get(p))); }\n};\nusing BIT = Fenwick<false>;\nusing XorBIT\
    \ = Fenwick<true>;\n\n// MinBIT \u306F\u6E1B\u5C11\u3001MaxBIT \u306F\u5897\u52A0\
    \u306E\u307F\u3002\u4E21\u5411\u304D\u306E\u6728\u3067\u4EFB\u610F\u533A\u9593\
    \u306E\u6975\u5024\u3092\u6C42\u3081\u308B\u3002\ntemplate <bool Max> struct ExtremeBIT\
    \ {\n    static constexpr long long e = Max ? -1000000000000000000LL : 1000000000000000000LL;\n\
    \    static long long op(long long a, long long b) { return Max ? max(a, b) :\
    \ min(a, b); }\n    int n;\n    vector<long long> a, b0, b1;\n    explicit ExtremeBIT(vector<long\
    \ long> v) : n(v.size()), a(move(v)), b0(n + 1, e), b1(n + 1, e) {\n        for\
    \ (int i = 1; i <= n; i++) {\n            b0[i] = op(b0[i], a[i - 1]);\n     \
    \       int j = i + (i & -i);\n            if (j <= n) b0[j] = op(b0[j], b0[i]);\n\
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
    \ = ExtremeBIT<false>;\nusing MaxBIT = ExtremeBIT<true>;\n\n#line 4 \"library-checker-submitcode/cpp-from-py/graph/vertex_add_subtree_sum_euler_tour.cpp\"\
    \n\nint main() {\n    ios::sync_with_stdio(false);\n    cin.tie(nullptr);\n\n\
    \    int n, q;\n    cin >> n >> q;\n    vector<long long> values(n);\n    for\
    \ (int i = 0; i < n; i++) {\n        cin >> values[i];\n    }\n    vector<vector<int>>\
    \ G(n);\n    for (int child = 1; child < n; child++) {\n        int parent;\n\
    \        cin >> parent;\n        int u = n - 1 - parent, v = n - 1 - child;\n\
    \        G[u].push_back(v);\n        G[v].push_back(u);\n    }\n    auto [tin,\
    \ tout, order] = euler_tour(G, n - 1);\n    vector<long long> init(n);\n    for\
    \ (int i = 0; i < n; i++) {\n        init[i] = values[n - 1 - order[i]];\n   \
    \ }\n    BIT bit(move(init));\n    for (int i = 0; i < q; i++) {\n        int\
    \ t, idx;\n        cin >> t >> idx;\n        int v = n - 1 - idx;\n        if\
    \ (t == 0) {\n            long long x;\n            cin >> x;\n            bit.add(tin[v],\
    \ x);\n        } else {\n            cout << bit.prod(tin[v], tout[v]) << '\\\
    n';\n        }\n    }\n    return 0;\n}\n"
  code: "// problem: https://judge.yosupo.jp/problem/vertex_add_subtree_sum\n#include\
    \ \"algorithm_library/cpp-from-py/graph/EulerTourOrder.cpp\"\n#include \"algorithm_library/cpp-from-py/data_structure/BIT.cpp\"\
    \n\nint main() {\n    ios::sync_with_stdio(false);\n    cin.tie(nullptr);\n\n\
    \    int n, q;\n    cin >> n >> q;\n    vector<long long> values(n);\n    for\
    \ (int i = 0; i < n; i++) {\n        cin >> values[i];\n    }\n    vector<vector<int>>\
    \ G(n);\n    for (int child = 1; child < n; child++) {\n        int parent;\n\
    \        cin >> parent;\n        int u = n - 1 - parent, v = n - 1 - child;\n\
    \        G[u].push_back(v);\n        G[v].push_back(u);\n    }\n    auto [tin,\
    \ tout, order] = euler_tour(G, n - 1);\n    vector<long long> init(n);\n    for\
    \ (int i = 0; i < n; i++) {\n        init[i] = values[n - 1 - order[i]];\n   \
    \ }\n    BIT bit(move(init));\n    for (int i = 0; i < q; i++) {\n        int\
    \ t, idx;\n        cin >> t >> idx;\n        int v = n - 1 - idx;\n        if\
    \ (t == 0) {\n            long long x;\n            cin >> x;\n            bit.add(tin[v],\
    \ x);\n        } else {\n            cout << bit.prod(tin[v], tout[v]) << '\\\
    n';\n        }\n    }\n    return 0;\n}\n"
  dependsOn:
  - algorithm_library/cpp-from-py/graph/EulerTourOrder.cpp
  - algorithm_library/cpp-from-py/data_structure/BIT.cpp
  isVerificationFile: false
  path: library-checker-submitcode/cpp-from-py/graph/vertex_add_subtree_sum_euler_tour.cpp
  requiredBy: []
  timestamp: '2026-12-23 15:38:29+09:00'
  verificationStatus: LIBRARY_NO_TESTS
  verifiedWith: []
documentation_of: library-checker-submitcode/cpp-from-py/graph/vertex_add_subtree_sum_euler_tour.cpp
layout: document
redirect_from:
- /library/library-checker-submitcode/cpp-from-py/graph/vertex_add_subtree_sum_euler_tour.cpp
- /library/library-checker-submitcode/cpp-from-py/graph/vertex_add_subtree_sum_euler_tour.cpp.html
title: library-checker-submitcode/cpp-from-py/graph/vertex_add_subtree_sum_euler_tour.cpp
---
