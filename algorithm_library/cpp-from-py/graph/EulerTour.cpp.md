---
data:
  _extendedDependsOn:
  - icon: ':warning:'
    path: algorithm_library/cpp-from-py/data_structure/BIT.cpp
    title: algorithm_library/cpp-from-py/data_structure/BIT.cpp
  _extendedRequiredBy:
  - icon: ':warning:'
    path: library-checker-submitcode/cpp-from-py/graph/lca_euler_tour.cpp
    title: library-checker-submitcode/cpp-from-py/graph/lca_euler_tour.cpp
  - icon: ':warning:'
    path: library-checker-submitcode/cpp-from-py/graph/vertex_add_path_sum_euler_tour.cpp
    title: library-checker-submitcode/cpp-from-py/graph/vertex_add_path_sum_euler_tour.cpp
  _extendedVerifiedWith: []
  _isVerificationFailed: false
  _pathExtension: cpp
  _verificationStatusIcon: ':warning:'
  attributes:
    links: []
  bundledCode: "#line 1 \"algorithm_library/cpp-from-py/data_structure/BIT.cpp\"\n\
    \n\n#include <bits/stdc++.h>\nusing namespace std;\n\n// \u3059\u3079\u3066 0-index\u3001\
    \u534A\u958B\u533A\u9593 [l, r)\u3002\nstruct RangeAddBIT {\n    int n;\n    vector<long\
    \ long> b0, b1;\n    explicit RangeAddBIT(int n) : n(n), b0(n), b1(n) {}\n   \
    \ explicit RangeAddBIT(const vector<long long>& a) : RangeAddBIT(a.size()) {\n\
    \        for (int i = 0; i < n; i++) {\n            long long d = a[i] - (i ?\
    \ a[i - 1] : 0);\n            b0[i] -= i * d;\n            b1[i] += d;\n     \
    \       int j = i | (i + 1);\n            if (j < n) {\n                b0[j]\
    \ += b0[i];\n                b1[j] += b1[i];\n            }\n        }\n    }\n\
    \    void rangeadd(int l, int r, long long x) {\n        assert(0 <= l && l <=\
    \ r && r <= n);\n        for (int i = l; i < n; i |= i + 1) {\n            b0[i]\
    \ -= l * x;\n            b1[i] += x;\n        }\n        for (int i = r; i < n;\
    \ i |= i + 1) {\n            b0[i] += r * x;\n            b1[i] -= x;\n      \
    \  }\n    }\n    long long prefix(int r) const {\n        long long a = 0, b =\
    \ 0;\n        for (int i = r; i; i &= i - 1) {\n            a += b0[i - 1];\n\
    \            b += b1[i - 1];\n        }\n        return a + b * r;\n    }\n  \
    \  long long sum(int l, int r) const { return prefix(r) - prefix(l); }\n    //\
    \ \u975E\u8CA0\u5217\u3067\u7D2F\u7A4D\u548C\u304C w \u4EE5\u4E0A\u306B\u306A\u308B\
    \u6700\u521D\u306E\u6DFB\u5B57\u3002\u898B\u3064\u304B\u3089\u306A\u3051\u308C\
    \u3070 n\u3002\n    int lower_bound(long long w) const {\n        int p = 0;\n\
    \        long long a = 0, b = 0;\n        for (int step = n ? 1 << (31 - __builtin_clz(n))\
    \ : 0; step; step >>= 1) {\n            int i = p + step;\n            if (i <=\
    \ n && a + b0[i - 1] + (b + b1[i - 1]) * i < w) {\n                p = i;\n  \
    \              a += b0[i - 1];\n                b += b1[i - 1];\n            }\n\
    \        }\n        return p;\n    }\n};\n\ntemplate <bool Xor> struct Fenwick\
    \ {\n    int n;\n    vector<long long> d;\n    static long long combine(long long\
    \ a, long long b) { return Xor ? a ^ b : a + b; }\n    static long long diff(long\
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
    \ = ExtremeBIT<false>;\nusing MaxBIT = ExtremeBIT<true>;\n\n#line 2 \"algorithm_library/cpp-from-py/graph/EulerTour.cpp\"\
    \n// \u884C\u304D\u304C\u3051\u306E\u8FBA\u3092\u6B63\u3001\u5E30\u308A\u304C\u3051\
    \u306E\u8FBA\u3092\u8CA0\u3067\u8A18\u9332\u3059\u308B\u3002\u8FBA\u756A\u53F7\
    \u306F 1 \u59CB\u307E\u308A\u3002\nstruct EulerTour {\n    int N, m = 0, root\
    \ = -1;\n    vector<vector<tuple<int, long long, int>>> G;\n    vector<int> _in,\
    \ _out, vs, es, depth, rank, order;\n    vector<long long> ws;\n    vector<vector<int>>\
    \ lca_tab;\n    BIT fen{0};\n    explicit EulerTour(int n) : N(n), G(n + 1) {}\n\
    \    void add_edge(int u, int v, long long w) {\n        ++m;\n        G[u].emplace_back(v,\
    \ w, m);\n        G[v].emplace_back(u, w, m);\n    }\n    void build_lca() {\n\
    \        rank.assign(N + 1, 0);\n        order.clear();\n        for (int i =\
    \ 0; i < (int)vs.size(); i++)\n            if (es[i] >= 0) {\n               \
    \ rank[vs[i]] = order.size();\n                order.push_back(vs[i]);\n     \
    \       }\n        lca_tab.assign(1, {});\n        for (int i = 1; i < (int)order.size();\
    \ ++i)\n            lca_tab[0].push_back(rank[abs(vs[_in[order[i]] - 1])]);\n\
    \        for (int w = 1; 2 * w < (int)order.size(); w *= 2) {\n            auto&\
    \ row = lca_tab.back();\n            vector<int> next(row.size() - w);\n     \
    \       for (int i = 0; i < (int)next.size(); ++i)\n                next[i] =\
    \ min(row[i], row[i + w]);\n            lca_tab.push_back(move(next));\n     \
    \   }\n    }\n    void build(int r, bool lca = true, bool path_sum = true) {\n\
    \        root = r;\n        fen = BIT(0);\n        lca_tab.clear();\n        vs.clear();\n\
    \        ws.clear();\n        es.clear();\n        depth.clear();\n        _in.assign(N\
    \ + 1, -1);\n        _out = _in;\n        vector<int> par(N + 1, -1), st{r};\n\
    \        int d = -1;\n        while (!st.empty()) {\n            int v = st.back();\n\
    \            st.pop_back();\n            long long w = 0;\n            int id\
    \ = 0;\n            if (v >= 0) {\n                _in[v] = _out[v] = vs.size();\n\
    \                ++d;\n                for (auto [u, c, i] : G[v]) {\n       \
    \             if (u == par[v]) {\n                        w = c;\n           \
    \             id = i;\n                    } else {\n                        par[u]\
    \ = v;\n                        st.push_back(~u);\n                        st.push_back(u);\n\
    \                    }\n                }\n            } else {\n            \
    \    int child = ~v;\n                v = -par[child];\n                _out[-v]\
    \ = vs.size();\n                --d;\n                w = -ws[_in[child]];\n \
    \               id = -es[_in[child]];\n            }\n            vs.push_back(v);\n\
    \            ws.push_back(w);\n            es.push_back(id);\n            depth.push_back(d);\n\
    \        }\n        if (path_sum) fen = BIT(ws);\n        if (lca) build_lca();\n\
    \    }\n    long long path_sum(int u) {\n        if (!fen.n) fen = BIT(ws);\n\
    \        return fen.prod0(_in[u] + 1);\n    }\n    int lca(int u, int v) {\n \
    \       if (_in[u] > _in[v]) swap(u, v);\n        if (_in[v] <= _out[u]) return\
    \ u;\n        if (lca_tab.empty()) build_lca();\n        int l = rank[u], r =\
    \ rank[v], k = 31 - __builtin_clz(r - l);\n        return order[min(lca_tab[k][l],\
    \ lca_tab[k][r - (1 << k)])];\n    }\n    long long get_distance(int u, int v)\
    \ {\n        return path_sum(u) + path_sum(v) - 2 * path_sum(lca(u, v));\n   \
    \ }\n};\n"
  code: "#include \"../data_structure/BIT.cpp\"\n// \u884C\u304D\u304C\u3051\u306E\
    \u8FBA\u3092\u6B63\u3001\u5E30\u308A\u304C\u3051\u306E\u8FBA\u3092\u8CA0\u3067\
    \u8A18\u9332\u3059\u308B\u3002\u8FBA\u756A\u53F7\u306F 1 \u59CB\u307E\u308A\u3002\
    \nstruct EulerTour {\n    int N, m = 0, root = -1;\n    vector<vector<tuple<int,\
    \ long long, int>>> G;\n    vector<int> _in, _out, vs, es, depth, rank, order;\n\
    \    vector<long long> ws;\n    vector<vector<int>> lca_tab;\n    BIT fen{0};\n\
    \    explicit EulerTour(int n) : N(n), G(n + 1) {}\n    void add_edge(int u, int\
    \ v, long long w) {\n        ++m;\n        G[u].emplace_back(v, w, m);\n     \
    \   G[v].emplace_back(u, w, m);\n    }\n    void build_lca() {\n        rank.assign(N\
    \ + 1, 0);\n        order.clear();\n        for (int i = 0; i < (int)vs.size();\
    \ i++)\n            if (es[i] >= 0) {\n                rank[vs[i]] = order.size();\n\
    \                order.push_back(vs[i]);\n            }\n        lca_tab.assign(1,\
    \ {});\n        for (int i = 1; i < (int)order.size(); ++i)\n            lca_tab[0].push_back(rank[abs(vs[_in[order[i]]\
    \ - 1])]);\n        for (int w = 1; 2 * w < (int)order.size(); w *= 2) {\n   \
    \         auto& row = lca_tab.back();\n            vector<int> next(row.size()\
    \ - w);\n            for (int i = 0; i < (int)next.size(); ++i)\n            \
    \    next[i] = min(row[i], row[i + w]);\n            lca_tab.push_back(move(next));\n\
    \        }\n    }\n    void build(int r, bool lca = true, bool path_sum = true)\
    \ {\n        root = r;\n        fen = BIT(0);\n        lca_tab.clear();\n    \
    \    vs.clear();\n        ws.clear();\n        es.clear();\n        depth.clear();\n\
    \        _in.assign(N + 1, -1);\n        _out = _in;\n        vector<int> par(N\
    \ + 1, -1), st{r};\n        int d = -1;\n        while (!st.empty()) {\n     \
    \       int v = st.back();\n            st.pop_back();\n            long long\
    \ w = 0;\n            int id = 0;\n            if (v >= 0) {\n               \
    \ _in[v] = _out[v] = vs.size();\n                ++d;\n                for (auto\
    \ [u, c, i] : G[v]) {\n                    if (u == par[v]) {\n              \
    \          w = c;\n                        id = i;\n                    } else\
    \ {\n                        par[u] = v;\n                        st.push_back(~u);\n\
    \                        st.push_back(u);\n                    }\n           \
    \     }\n            } else {\n                int child = ~v;\n             \
    \   v = -par[child];\n                _out[-v] = vs.size();\n                --d;\n\
    \                w = -ws[_in[child]];\n                id = -es[_in[child]];\n\
    \            }\n            vs.push_back(v);\n            ws.push_back(w);\n \
    \           es.push_back(id);\n            depth.push_back(d);\n        }\n  \
    \      if (path_sum) fen = BIT(ws);\n        if (lca) build_lca();\n    }\n  \
    \  long long path_sum(int u) {\n        if (!fen.n) fen = BIT(ws);\n        return\
    \ fen.prod0(_in[u] + 1);\n    }\n    int lca(int u, int v) {\n        if (_in[u]\
    \ > _in[v]) swap(u, v);\n        if (_in[v] <= _out[u]) return u;\n        if\
    \ (lca_tab.empty()) build_lca();\n        int l = rank[u], r = rank[v], k = 31\
    \ - __builtin_clz(r - l);\n        return order[min(lca_tab[k][l], lca_tab[k][r\
    \ - (1 << k)])];\n    }\n    long long get_distance(int u, int v) {\n        return\
    \ path_sum(u) + path_sum(v) - 2 * path_sum(lca(u, v));\n    }\n};\n"
  dependsOn:
  - algorithm_library/cpp-from-py/data_structure/BIT.cpp
  isVerificationFile: false
  path: algorithm_library/cpp-from-py/graph/EulerTour.cpp
  requiredBy:
  - library-checker-submitcode/cpp-from-py/graph/vertex_add_path_sum_euler_tour.cpp
  - library-checker-submitcode/cpp-from-py/graph/lca_euler_tour.cpp
  timestamp: '2026-12-23 12:45:38+09:00'
  verificationStatus: LIBRARY_NO_TESTS
  verifiedWith: []
documentation_of: algorithm_library/cpp-from-py/graph/EulerTour.cpp
layout: document
redirect_from:
- /library/algorithm_library/cpp-from-py/graph/EulerTour.cpp
- /library/algorithm_library/cpp-from-py/graph/EulerTour.cpp.html
title: algorithm_library/cpp-from-py/graph/EulerTour.cpp
---
