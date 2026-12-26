---
data:
  _extendedDependsOn:
  - icon: ':warning:'
    path: algorithm_library/cpp-from-py/data_structure/Segtree.cpp
    title: algorithm_library/cpp-from-py/data_structure/Segtree.cpp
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
    - https://judge.yosupo.jp/problem/vertex_set_path_composite
  bundledCode: "#line 1 \"library-checker-submitcode/cpp-from-py/graph/vertex_set_path_composite.cpp\"\
    \n// problem: https://judge.yosupo.jp/problem/vertex_set_path_composite\n#line\
    \ 1 \"algorithm_library/cpp-from-py/graph/LCA.cpp\"\n#include <bits/stdc++.h>\n\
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
    \        return a != b || (a && lca(u, v) == via);\n    }\n};\n#line 2 \"algorithm_library/cpp-from-py/data_structure/Segtree.cpp\"\
    \n#ifndef CPP_FROM_PY_SEGTREE\n#define CPP_FROM_PY_SEGTREE\nusing namespace std;\n\
    \nnamespace segtree_detail {\n// \u8449\u306E\u6DFB\u5B57\u3067 l < r\u3002\u6700\
    \u4E0A\u4F4D\u306E\u7570\u306A\u308B\u30D3\u30C3\u30C8\u3067\u533A\u9593\u3092\
    \u4E8C\u5206\u3059\u308B\u3002\n// \u4E21\u5074\u306E\u9577\u3055\u306E\u7ACB\u3063\
    \u305F\u30D3\u30C3\u30C8\u304C\u7BC0\u70B9\u306E\u5E45\u3092\u8868\u3059\u3002\
    \u5DE6\u53F3\u3068\u3082\u5916\u5074\u304B\u3089\u9806\u306B\u5217\u6319\u3059\
    \u308B\u3002\ntemplate <class Left, class Right>\nvoid cover(int l, int r, Left\
    \ left, Right right) {\n    int h = 31 - __builtin_clz(l ^ r), mid = (r >> h)\
    \ << h;\n    for (int w = mid - l; w; w &= w - 1) left((mid - w) >> __builtin_ctz(w));\n\
    \    for (int w = r - mid; w; w &= w - 1) right(((mid + w) >> __builtin_ctz(w))\
    \ - 1);\n}\n}  // namespace segtree_detail\n\n// 0-index\u3001\u534A\u958B\u533A\
    \u9593 [l,r)\u3002check(e) \u306F\u771F\u3067\u5358\u8ABF\u3068\u3059\u308B\u3002\
    \ntemplate <class T, class Op> struct segtree {\n    int n, z = 1;\n    Op op;\n\
    \    T e;\n    vector<T> d;\n    segtree(const vector<T>& v, Op op, T e) : n(v.size()),\
    \ op(op), e(e) {\n        while (z < n)\n            z *= 2;\n        d.assign(2\
    \ * z, e);\n        copy(v.begin(), v.end(), d.begin() + z);\n        for (int\
    \ i = z - 1; i; i--)\n            pull(i);\n    }\n    void pull(int i) { d[i]\
    \ = op(d[2 * i], d[2 * i + 1]); }\n    void set(int p, T x) {\n        assert(0\
    \ <= p && p < n);\n        p += z;\n        d[p] = x;\n        while (p > 1)\n\
    \            pull(p >>= 1);\n    }\n    T get(int p) const {\n        assert(0\
    \ <= p && p < n);\n        return d[z + p];\n    }\n    void add(int p, T x) {\
    \ set(p, get(p) + x); }\n    T prod(int l, int r) const {\n        assert(0 <=\
    \ l && l <= r && r <= n);\n        if (l == r) return e;\n        if (l == 0 &&\
    \ r == n) return all_prod();\n        T a = e, b = e;\n        segtree_detail::cover(l\
    \ + z, r + z, [&](int i) { a = op(a, d[i]); },\n                             \
    \ [&](int i) { b = op(d[i], b); });\n        return op(a, b);\n    }\n    T all_prod()\
    \ const { return d[1]; }\n    template <class Check> int max_right(int l, Check\
    \ check) const {\n        assert(0 <= l && l <= n && check(e));\n        if (l\
    \ == n) return n;\n        T acc = e;\n        l += z;\n        do {\n       \
    \     while (!(l & 1))\n                l /= 2;\n            T next = op(acc,\
    \ d[l]);\n            if (!check(next)) {\n                while (l < z) {\n \
    \                   l *= 2;\n                    next = op(acc, d[l]);\n     \
    \               if (check(next)) {\n                        acc = next;\n    \
    \                    ++l;\n                    }\n                }\n        \
    \        return l - z;\n            }\n            acc = next;\n            ++l;\n\
    \        } while ((l & -l) != l);\n        return n;\n    }\n    template <class\
    \ Check> int min_left(int r, Check check) const {\n        assert(0 <= r && r\
    \ <= n && check(e));\n        if (!r) return 0;\n        T acc = e;\n        r\
    \ += z;\n        do {\n            --r;\n            while (r > 1 && (r & 1))\n\
    \                r /= 2;\n            T next = op(d[r], acc);\n            if\
    \ (!check(next)) {\n                while (r < z) {\n                    r = 2\
    \ * r + 1;\n                    next = op(d[r], acc);\n                    if\
    \ (check(next)) {\n                        acc = next;\n                     \
    \   --r;\n                    }\n                }\n                return r +\
    \ 1 - z;\n            }\n            acc = next;\n        } while ((r & -r) !=\
    \ r);\n        return 0;\n    }\n};\n#endif\n#line 4 \"library-checker-submitcode/cpp-from-py/graph/vertex_set_path_composite.cpp\"\
    \n\nconstexpr long long MOD = 998244353;\n\nint main() {\n    ios::sync_with_stdio(false);\n\
    \    cin.tie(nullptr);\n\n    int n, q;\n    cin >> n >> q;\n    using F = array<long\
    \ long, 3>;\n    vector<F> functions(n);\n    for (auto& [a, b, rev_b] : functions)\
    \ {\n        cin >> a >> b;\n        rev_b = b;\n    }\n    vector<pair<int, int>>\
    \ edges(n - 1);\n    for (auto& [u, v] : edges) cin >> u >> v;\n    LCA tree(n,\
    \ edges);\n    vector<F> init(n);\n    for (int i = 0; i < n; ++i) init[i] = functions[tree.order[i]];\n\
    \    // \u9806\u65B9\u5411\u3068\u9006\u65B9\u5411\u3067\u50BE\u304D\u306F\u540C\
    \u3058\u306A\u306E\u3067\u3001\u5207\u7247\u3060\u3051\u4E21\u65B9\u5411\u3092\
    \u6301\u3064\u3002\n    auto compose = [](F left, F right) -> F {\n        auto\
    \ [a, b, rev_b] = left;\n        auto [c, d, rev_d] = right;\n        return {a\
    \ * c % MOD, (b * c + d) % MOD, (rev_d * a + rev_b) % MOD};\n    };\n    segtree<F,\
    \ decltype(compose)> seg(init, compose, F{1, 0, 0});\n    while (q--) {\n    \
    \    int t, u, v;\n        long long x;\n        cin >> t >> u >> v >> x;\n  \
    \      if (t == 0) {\n            seg.set(tree.tin[u], F{v, x, x});\n        }\
    \ else {\n            for (auto [l, r] : tree.path_segments(u, v, true)) {\n \
    \               auto [a, b, rev_b] = seg.prod(min(l, r), max(l, r));\n       \
    \         x = (a * x + (l < r ? b : rev_b)) % MOD;\n            }\n          \
    \  cout << x << '\\n';\n        }\n    }\n}\n"
  code: "// problem: https://judge.yosupo.jp/problem/vertex_set_path_composite\n#include\
    \ \"algorithm_library/cpp-from-py/graph/LCA.cpp\"\n#include \"algorithm_library/cpp-from-py/data_structure/Segtree.cpp\"\
    \n\nconstexpr long long MOD = 998244353;\n\nint main() {\n    ios::sync_with_stdio(false);\n\
    \    cin.tie(nullptr);\n\n    int n, q;\n    cin >> n >> q;\n    using F = array<long\
    \ long, 3>;\n    vector<F> functions(n);\n    for (auto& [a, b, rev_b] : functions)\
    \ {\n        cin >> a >> b;\n        rev_b = b;\n    }\n    vector<pair<int, int>>\
    \ edges(n - 1);\n    for (auto& [u, v] : edges) cin >> u >> v;\n    LCA tree(n,\
    \ edges);\n    vector<F> init(n);\n    for (int i = 0; i < n; ++i) init[i] = functions[tree.order[i]];\n\
    \    // \u9806\u65B9\u5411\u3068\u9006\u65B9\u5411\u3067\u50BE\u304D\u306F\u540C\
    \u3058\u306A\u306E\u3067\u3001\u5207\u7247\u3060\u3051\u4E21\u65B9\u5411\u3092\
    \u6301\u3064\u3002\n    auto compose = [](F left, F right) -> F {\n        auto\
    \ [a, b, rev_b] = left;\n        auto [c, d, rev_d] = right;\n        return {a\
    \ * c % MOD, (b * c + d) % MOD, (rev_d * a + rev_b) % MOD};\n    };\n    segtree<F,\
    \ decltype(compose)> seg(init, compose, F{1, 0, 0});\n    while (q--) {\n    \
    \    int t, u, v;\n        long long x;\n        cin >> t >> u >> v >> x;\n  \
    \      if (t == 0) {\n            seg.set(tree.tin[u], F{v, x, x});\n        }\
    \ else {\n            for (auto [l, r] : tree.path_segments(u, v, true)) {\n \
    \               auto [a, b, rev_b] = seg.prod(min(l, r), max(l, r));\n       \
    \         x = (a * x + (l < r ? b : rev_b)) % MOD;\n            }\n          \
    \  cout << x << '\\n';\n        }\n    }\n}\n"
  dependsOn:
  - algorithm_library/cpp-from-py/graph/LCA.cpp
  - algorithm_library/cpp-from-py/data_structure/Segtree.cpp
  isVerificationFile: false
  path: library-checker-submitcode/cpp-from-py/graph/vertex_set_path_composite.cpp
  requiredBy: []
  timestamp: '2026-12-26 10:29:02+09:00'
  verificationStatus: LIBRARY_NO_TESTS
  verifiedWith: []
documentation_of: library-checker-submitcode/cpp-from-py/graph/vertex_set_path_composite.cpp
layout: document
redirect_from:
- /library/library-checker-submitcode/cpp-from-py/graph/vertex_set_path_composite.cpp
- /library/library-checker-submitcode/cpp-from-py/graph/vertex_set_path_composite.cpp.html
title: library-checker-submitcode/cpp-from-py/graph/vertex_set_path_composite.cpp
---
