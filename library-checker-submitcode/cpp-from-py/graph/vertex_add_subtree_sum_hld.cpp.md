---
data:
  _extendedDependsOn:
  - icon: ':warning:'
    path: algorithm_library/cpp-from-py/data_structure/BIT.cpp
    title: algorithm_library/cpp-from-py/data_structure/BIT.cpp
  - icon: ':warning:'
    path: algorithm_library/cpp-from-py/graph/LCA.cpp
    title: algorithm_library/cpp-from-py/graph/LCA.cpp
  _extendedRequiredBy: []
  _extendedVerifiedWith: []
  _isVerificationFailed: false
  _pathExtension: cpp
  _verificationStatusIcon: ':warning:'
  attributes:
    links:
    - https://judge.yosupo.jp/problem/vertex_add_subtree_sum
  bundledCode: "#line 1 \"library-checker-submitcode/cpp-from-py/graph/vertex_add_subtree_sum_hld.cpp\"\
    \n// problem: https://judge.yosupo.jp/problem/vertex_add_subtree_sum\n#line 1\
    \ \"algorithm_library/cpp-from-py/graph/LCA.cpp\"\n#include <bits/stdc++.h>\n\
    using namespace std;\n\n// \u8FBA\u30EA\u30B9\u30C8\u304B\u3089\u91CD\u8EFD\u5206\
    \u89E3\u3002\u69CB\u7BC9\u30FB\u7A7A\u9593 O(n)\u3001LCA O(log n)\u3002\nstruct\
    \ LCA {\n    vector<int> par, dep, siz, tin, jmp, order;\n    LCA(int n, const\
    \ vector<pair<int, int>>& edges, int r = 0)\n        : par(n + 1), dep(n + 1,\
    \ -1), siz(n + 1, 1), tin(n + 1), jmp(n + 1, -1), order(n) {\n        // \u8449\
    \u3092\u53D6\u308A\u9664\u304F\u3068\u304D\u3001\u6B8B\u3063\u3066\u3044\u308B\
    \u96A3\u63A5\u9802\u70B9\u306E XOR \u304C\u305D\u306E\u8449\u306E\u89AA\u306B\u306A\
    \u308B\u3002\n        vector<int> deg(n + 1), heavy(n + 1, -1), leaves;\n    \
    \    leaves.reserve(n);\n        for (auto [u, v] : edges) {\n            ++deg[u];\n\
    \            ++deg[v];\n            par[u] ^= v;\n            par[v] ^= u;\n \
    \       }\n        for (int u = 0; u <= n; ++u) {\n            if (!deg[u]) par[u]\
    \ = -1;\n            if (deg[u] == 1 && u != r) leaves.push_back(u);\n       \
    \ }\n        for (size_t i = 0; i < leaves.size(); ++i) {\n            int u =\
    \ leaves[i], v = par[u];\n            siz[v] += siz[u];\n            if (heavy[v]\
    \ < 0 || siz[heavy[v]] < siz[u]) heavy[v] = u;\n            par[v] ^= u;\n   \
    \         if (--deg[v] == 1 && v != r) leaves.push_back(v);\n        }\n\n   \
    \     // \u9006\u9806\u306A\u3089\u89AA\u306E\u533A\u9593\u304C\u78BA\u5B9A\u6E08\
    \u307F\u3002\u91CD\u3044\u5B50\u3092\u5148\u982D\u3001\u8EFD\u3044\u5B50\u3092\
    \u672B\u5C3E\u304B\u3089\u8A70\u3081\u308B\u3002\n        par[r] = -1;\n     \
    \   dep[r] = 0;\n        order[0] = r;\n        auto& end = deg;\n        end[r]\
    \ = siz[r];\n        for (auto it = leaves.rbegin(); it != leaves.rend(); ++it)\
    \ {\n            int u = *it, v = par[u];\n            dep[u] = dep[v] + 1;\n\
    \            if (u == heavy[v]) {\n                tin[u] = tin[v] + 1;\n    \
    \            jmp[u] = jmp[v];\n            } else {\n                end[v] -=\
    \ siz[u];\n                tin[u] = end[v];\n                jmp[u] = v;\n   \
    \         }\n            end[u] = tin[u] + siz[u];\n            order[tin[u]]\
    \ = u;\n        }\n    }\n    bool is_in_subtree(int u, int v) const { return\
    \ tin[u] <= tin[v] && tin[v] < tin[u] + siz[u]; }\n    int lca(int u, int v) const\
    \ {\n        if (tin[u] > tin[v]) swap(u, v);\n        int l = tin[u];\n     \
    \   if (tin[v] < l + siz[u]) return u;\n        do {\n            v = jmp[v];\n\
    \        } while (l < tin[v]);\n        return v;\n    }\n    // jmp[v] \u306F\
    \u91CD\u3044\u30D1\u30B9\u306E\u5148\u982D\u306E\u89AA\u3002\u7BC4\u56F2\u5916\
    \u306A\u3089 -1\u3002O(log n)\n    int kth_ancestor(int v, int k) const {\n  \
    \      if (k < 0 || k > dep[v]) return -1;\n        int target = dep[v] - k;\n\
    \        while (jmp[v] >= 0 && dep[jmp[v]] >= target) v = jmp[v];\n        return\
    \ order[tin[v] - (dep[v] - target)];\n    }\n    // u \u304B\u3089 v \u306B\u5411\
    \u304B\u3063\u3066 k \u8FBA\u9032\u3093\u3060\u9802\u70B9\u3002\u7BC4\u56F2\u5916\
    \u306A\u3089 -1\u3002O(log n)\n    int jump(int u, int v, int k) const {\n   \
    \     int a = lca(u, v), up = dep[u] - dep[a];\n        if (k <= up) return kth_ancestor(u,\
    \ k);\n        return kth_ancestor(v, up + dep[v] - dep[a] - k);\n    }\n    //\
    \ v \u81EA\u8EAB\u3092\u542B\u3080\u90E8\u5206\u6728\u306E order \u4E0A\u306E\u534A\
    \u958B\u533A\u9593 [l, r)\u3002O(1)\n    pair<int, int> subtree_range(int v) const\
    \ { return {tin[v], tin[v] + siz[v]}; }\n    // \u4E21\u7AEF\u3092\u542B\u3080\
    \ u \u2192 v \u306E\u534A\u958B\u533A\u9593\u5217\u3002directed \u306A\u3089\u9006\
    \u5411\u304D\u306F (r, l) \u3067\u8FD4\u3059\u3002O(log n)\n    vector<pair<int,\
    \ int>> path_segments(int u, int v, bool directed = false) const {\n        int\
    \ d = dep[lca(u, v)];\n        vector<pair<int, int>> left, right;\n        while\
    \ (jmp[u] >= 0 && dep[jmp[u]] >= d) {\n            int p = jmp[u], r = tin[u]\
    \ + 1, l = r - (dep[u] - dep[p]);\n            if (directed) swap(l, r);\n   \
    \         left.emplace_back(l, r);\n            u = p;\n        }\n        while\
    \ (jmp[v] >= 0 && dep[jmp[v]] >= d) {\n            int p = jmp[v], r = tin[v]\
    \ + 1;\n            right.emplace_back(r - (dep[v] - dep[p]), r);\n          \
    \  v = p;\n        }\n        int l = min(tin[u], tin[v]), r = max(tin[u], tin[v])\
    \ + 1;\n        if (directed && tin[u] > tin[v]) swap(l, r);\n        left.emplace_back(l,\
    \ r);\n        left.insert(left.end(), right.rbegin(), right.rend());\n      \
    \  return left;\n    }\n    int get_distance(int u, int v) const { return dep[u]\
    \ + dep[v] - 2 * dep[lca(u, v)]; }\n    bool is_on_path(int u, int v, int via)\
    \ const {\n        bool a = is_in_subtree(via, u), b = is_in_subtree(via, v);\n\
    \        return a != b || (a && lca(u, v) == via);\n    }\n};\n#line 1 \"algorithm_library/cpp-from-py/data_structure/BIT.cpp\"\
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
    \ = ExtremeBIT<false>;\nusing MaxBIT = ExtremeBIT<true>;\n\n#line 4 \"library-checker-submitcode/cpp-from-py/graph/vertex_add_subtree_sum_hld.cpp\"\
    \n\nint main() {\n    ios::sync_with_stdio(false);\n    cin.tie(nullptr);\n\n\
    \    int n, q;\n    cin >> n >> q;\n    vector<long long> values(n);\n    for\
    \ (auto& x : values) cin >> x;\n    vector<pair<int, int>> edges(n - 1);\n   \
    \ for (int v = 1; v < n; ++v) {\n        cin >> edges[v - 1].first;\n        edges[v\
    \ - 1].second = v;\n    }\n    LCA tree(n, edges);\n    vector<long long> init(n);\n\
    \    for (int i = 0; i < n; ++i) init[i] = values[tree.order[i]];\n    BIT bit(move(init));\n\
    \    while (q--) {\n        int t, v;\n        cin >> t >> v;\n        if (t ==\
    \ 0) {\n            long long x;\n            cin >> x;\n            bit.add(tree.tin[v],\
    \ x);\n        } else {\n            auto [l, r] = tree.subtree_range(v);\n  \
    \          cout << bit.prod(l, r) << '\\n';\n        }\n    }\n}\n"
  code: "// problem: https://judge.yosupo.jp/problem/vertex_add_subtree_sum\n#include\
    \ \"algorithm_library/cpp-from-py/graph/LCA.cpp\"\n#include \"algorithm_library/cpp-from-py/data_structure/BIT.cpp\"\
    \n\nint main() {\n    ios::sync_with_stdio(false);\n    cin.tie(nullptr);\n\n\
    \    int n, q;\n    cin >> n >> q;\n    vector<long long> values(n);\n    for\
    \ (auto& x : values) cin >> x;\n    vector<pair<int, int>> edges(n - 1);\n   \
    \ for (int v = 1; v < n; ++v) {\n        cin >> edges[v - 1].first;\n        edges[v\
    \ - 1].second = v;\n    }\n    LCA tree(n, edges);\n    vector<long long> init(n);\n\
    \    for (int i = 0; i < n; ++i) init[i] = values[tree.order[i]];\n    BIT bit(move(init));\n\
    \    while (q--) {\n        int t, v;\n        cin >> t >> v;\n        if (t ==\
    \ 0) {\n            long long x;\n            cin >> x;\n            bit.add(tree.tin[v],\
    \ x);\n        } else {\n            auto [l, r] = tree.subtree_range(v);\n  \
    \          cout << bit.prod(l, r) << '\\n';\n        }\n    }\n}\n"
  dependsOn:
  - algorithm_library/cpp-from-py/graph/LCA.cpp
  - algorithm_library/cpp-from-py/data_structure/BIT.cpp
  isVerificationFile: false
  path: library-checker-submitcode/cpp-from-py/graph/vertex_add_subtree_sum_hld.cpp
  requiredBy: []
  timestamp: '2026-12-26 10:29:02+09:00'
  verificationStatus: LIBRARY_NO_TESTS
  verifiedWith: []
documentation_of: library-checker-submitcode/cpp-from-py/graph/vertex_add_subtree_sum_hld.cpp
layout: document
redirect_from:
- /library/library-checker-submitcode/cpp-from-py/graph/vertex_add_subtree_sum_hld.cpp
- /library/library-checker-submitcode/cpp-from-py/graph/vertex_add_subtree_sum_hld.cpp.html
title: library-checker-submitcode/cpp-from-py/graph/vertex_add_subtree_sum_hld.cpp
---
