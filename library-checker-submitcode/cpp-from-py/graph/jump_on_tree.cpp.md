---
data:
  _extendedDependsOn:
  - icon: ':warning:'
    path: algorithm_library/cpp-from-py/graph/LCA.cpp
    title: algorithm_library/cpp-from-py/graph/LCA.cpp
  - icon: ':warning:'
    path: algorithm_library/cpp-from-py/techniques/Doubling.cpp
    title: algorithm_library/cpp-from-py/techniques/Doubling.cpp
  _extendedRequiredBy: []
  _extendedVerifiedWith: []
  _isVerificationFailed: false
  _pathExtension: cpp
  _verificationStatusIcon: ':warning:'
  attributes:
    links:
    - https://judge.yosupo.jp/problem/jump_on_tree
  bundledCode: "#line 1 \"library-checker-submitcode/cpp-from-py/graph/jump_on_tree.cpp\"\
    \n// problem: https://judge.yosupo.jp/problem/jump_on_tree\n#line 1 \"algorithm_library/cpp-from-py/graph/LCA.cpp\"\
    \n#include <bits/stdc++.h>\nusing namespace std;\n\n// \u8FBA\u30EA\u30B9\u30C8\
    \u304B\u3089\u91CD\u8EFD\u5206\u89E3\u3002\u69CB\u7BC9\u30FB\u7A7A\u9593 O(n)\u3001\
    LCA O(log n)\u3002\nstruct LCA {\n    vector<int> par, dep, siz, tin, jmp, order;\n\
    \    LCA(int n, const vector<pair<int, int>>& edges, int r = 0)\n        : par(n\
    \ + 1), dep(n + 1, -1), siz(n + 1, 1), tin(n + 1), jmp(n + 1, -1), order(n) {\n\
    \        // \u8449\u3092\u53D6\u308A\u9664\u304F\u3068\u304D\u3001\u6B8B\u3063\
    \u3066\u3044\u308B\u96A3\u63A5\u9802\u70B9\u306E XOR \u304C\u305D\u306E\u8449\u306E\
    \u89AA\u306B\u306A\u308B\u3002\n        vector<int> deg(n + 1), heavy(n + 1, -1),\
    \ leaves;\n        leaves.reserve(n);\n        for (auto [u, v] : edges) {\n \
    \           ++deg[u];\n            ++deg[v];\n            par[u] ^= v;\n     \
    \       par[v] ^= u;\n        }\n        for (int u = 0; u <= n; ++u) {\n    \
    \        if (!deg[u]) par[u] = -1;\n            if (deg[u] == 1 && u != r) leaves.push_back(u);\n\
    \        }\n        for (size_t i = 0; i < leaves.size(); ++i) {\n           \
    \ int u = leaves[i], v = par[u];\n            siz[v] += siz[u];\n            if\
    \ (heavy[v] < 0 || siz[heavy[v]] < siz[u]) heavy[v] = u;\n            par[v] ^=\
    \ u;\n            if (--deg[v] == 1 && v != r) leaves.push_back(v);\n        }\n\
    \n        // \u9006\u9806\u306A\u3089\u89AA\u306E\u533A\u9593\u304C\u78BA\u5B9A\
    \u6E08\u307F\u3002\u91CD\u3044\u5B50\u3092\u5148\u982D\u3001\u8EFD\u3044\u5B50\
    \u3092\u672B\u5C3E\u304B\u3089\u8A70\u3081\u308B\u3002\n        par[r] = -1;\n\
    \        dep[r] = 0;\n        order[0] = r;\n        auto& end = deg;\n      \
    \  end[r] = siz[r];\n        for (auto it = leaves.rbegin(); it != leaves.rend();\
    \ ++it) {\n            int u = *it, v = par[u];\n            dep[u] = dep[v] +\
    \ 1;\n            if (u == heavy[v]) {\n                tin[u] = tin[v] + 1;\n\
    \                jmp[u] = jmp[v];\n            } else {\n                end[v]\
    \ -= siz[u];\n                tin[u] = end[v];\n                jmp[u] = v;\n\
    \            }\n            end[u] = tin[u] + siz[u];\n            order[tin[u]]\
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
    \        return a != b || (a && lca(u, v) == via);\n    }\n};\n#line 2 \"algorithm_library/cpp-from-py/techniques/Doubling.cpp\"\
    \nusing namespace std;\n\nvector<vector<int>> doubling(const vector<int>& nxt,\
    \ unsigned long long max_steps) {\n    vector<vector<int>> dp{nxt};\n    for (max_steps\
    \ >>= 1; max_steps; max_steps >>= 1) {\n        const auto& prev = dp.back();\n\
    \        vector<int> row;\n        row.reserve(nxt.size());\n        for (int\
    \ u : prev)\n            row.push_back(prev[u]);\n        dp.push_back(move(row));\n\
    \    }\n    return dp;\n}\nint query(const vector<vector<int>>& dp, int j, unsigned\
    \ long long k) {\n    for (; k; k &= k - 1)\n        j = dp[__builtin_ctzll(k)][j];\n\
    \    return j;\n}\n#line 4 \"library-checker-submitcode/cpp-from-py/graph/jump_on_tree.cpp\"\
    \n\nint main() {\n    ios::sync_with_stdio(false);\n    cin.tie(nullptr);\n\n\
    \    int N, Q;\n    cin >> N >> Q;\n    vector<pair<int, int>> edges(N - 1);\n\
    \    for (int i = 0; i < N - 1; i++) {\n        cin >> edges[i].first >> edges[i].second;\n\
    \    }\n    LCA tree(N, edges);\n    vector<int> nxt(N);\n    for (int i = 0;\
    \ i < N; i++) {\n        nxt[i] = max(0, tree.par[i]);\n    }\n    auto dp = doubling(nxt,\
    \ N - 1);\n    for (int i = 0; i < Q; i++) {\n        int u, v, k;\n        cin\
    \ >> u >> v >> k;\n        int ancestor = tree.lca(u, v);\n        int up = tree.dep[u]\
    \ - tree.dep[ancestor];\n        int distance = up + tree.dep[v] - tree.dep[ancestor];\n\
    \        if (k > distance) {\n            cout << -1 << '\\n';\n        } else\
    \ if (k <= up) {\n            cout << query(dp, u, k) << '\\n';\n        } else\
    \ {\n            cout << query(dp, v, distance - k) << '\\n';\n        }\n   \
    \ }\n    return 0;\n}\n"
  code: "// problem: https://judge.yosupo.jp/problem/jump_on_tree\n#include \"algorithm_library/cpp-from-py/graph/LCA.cpp\"\
    \n#include \"algorithm_library/cpp-from-py/techniques/Doubling.cpp\"\n\nint main()\
    \ {\n    ios::sync_with_stdio(false);\n    cin.tie(nullptr);\n\n    int N, Q;\n\
    \    cin >> N >> Q;\n    vector<pair<int, int>> edges(N - 1);\n    for (int i\
    \ = 0; i < N - 1; i++) {\n        cin >> edges[i].first >> edges[i].second;\n\
    \    }\n    LCA tree(N, edges);\n    vector<int> nxt(N);\n    for (int i = 0;\
    \ i < N; i++) {\n        nxt[i] = max(0, tree.par[i]);\n    }\n    auto dp = doubling(nxt,\
    \ N - 1);\n    for (int i = 0; i < Q; i++) {\n        int u, v, k;\n        cin\
    \ >> u >> v >> k;\n        int ancestor = tree.lca(u, v);\n        int up = tree.dep[u]\
    \ - tree.dep[ancestor];\n        int distance = up + tree.dep[v] - tree.dep[ancestor];\n\
    \        if (k > distance) {\n            cout << -1 << '\\n';\n        } else\
    \ if (k <= up) {\n            cout << query(dp, u, k) << '\\n';\n        } else\
    \ {\n            cout << query(dp, v, distance - k) << '\\n';\n        }\n   \
    \ }\n    return 0;\n}\n"
  dependsOn:
  - algorithm_library/cpp-from-py/graph/LCA.cpp
  - algorithm_library/cpp-from-py/techniques/Doubling.cpp
  isVerificationFile: false
  path: library-checker-submitcode/cpp-from-py/graph/jump_on_tree.cpp
  requiredBy: []
  timestamp: '2026-12-26 10:29:02+09:00'
  verificationStatus: LIBRARY_NO_TESTS
  verifiedWith: []
documentation_of: library-checker-submitcode/cpp-from-py/graph/jump_on_tree.cpp
layout: document
redirect_from:
- /library/library-checker-submitcode/cpp-from-py/graph/jump_on_tree.cpp
- /library/library-checker-submitcode/cpp-from-py/graph/jump_on_tree.cpp.html
title: library-checker-submitcode/cpp-from-py/graph/jump_on_tree.cpp
---
