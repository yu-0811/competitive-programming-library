---
data:
  _extendedDependsOn: []
  _extendedRequiredBy:
  - icon: ':warning:'
    path: library-checker-submitcode/cpp-from-py/graph/jump_on_tree.cpp
    title: library-checker-submitcode/cpp-from-py/graph/jump_on_tree.cpp
  - icon: ':warning:'
    path: library-checker-submitcode/cpp-from-py/graph/jump_on_tree_hld.cpp
    title: library-checker-submitcode/cpp-from-py/graph/jump_on_tree_hld.cpp
  - icon: ':warning:'
    path: library-checker-submitcode/cpp-from-py/graph/lca.cpp
    title: library-checker-submitcode/cpp-from-py/graph/lca.cpp
  - icon: ':warning:'
    path: library-checker-submitcode/cpp-from-py/graph/vertex_add_path_sum_hld.cpp
    title: library-checker-submitcode/cpp-from-py/graph/vertex_add_path_sum_hld.cpp
  - icon: ':warning:'
    path: library-checker-submitcode/cpp-from-py/graph/vertex_add_subtree_sum_hld.cpp
    title: library-checker-submitcode/cpp-from-py/graph/vertex_add_subtree_sum_hld.cpp
  - icon: ':warning:'
    path: library-checker-submitcode/cpp-from-py/graph/vertex_set_path_composite.cpp
    title: library-checker-submitcode/cpp-from-py/graph/vertex_set_path_composite.cpp
  _extendedVerifiedWith: []
  _isVerificationFailed: false
  _pathExtension: cpp
  _verificationStatusIcon: ':warning:'
  attributes:
    links: []
  bundledCode: "#line 1 \"algorithm_library/cpp-from-py/graph/LCA.cpp\"\n#include\
    \ <bits/stdc++.h>\nusing namespace std;\n\n// \u8FBA\u30EA\u30B9\u30C8\u304B\u3089\
    \u91CD\u8EFD\u5206\u89E3\u3002\u69CB\u7BC9\u30FB\u7A7A\u9593 O(n)\u3001LCA O(log\
    \ n)\u3002\nstruct LCA {\n    vector<int> par, dep, siz, tin, jmp, order;\n  \
    \  LCA(int n, const vector<pair<int, int>>& edges, int r = 0)\n        : par(n\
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
    \        return a != b || (a && lca(u, v) == via);\n    }\n};\n"
  code: "#include <bits/stdc++.h>\nusing namespace std;\n\n// \u8FBA\u30EA\u30B9\u30C8\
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
    \        return a != b || (a && lca(u, v) == via);\n    }\n};\n"
  dependsOn: []
  isVerificationFile: false
  path: algorithm_library/cpp-from-py/graph/LCA.cpp
  requiredBy:
  - library-checker-submitcode/cpp-from-py/graph/vertex_add_subtree_sum_hld.cpp
  - library-checker-submitcode/cpp-from-py/graph/lca.cpp
  - library-checker-submitcode/cpp-from-py/graph/jump_on_tree_hld.cpp
  - library-checker-submitcode/cpp-from-py/graph/vertex_set_path_composite.cpp
  - library-checker-submitcode/cpp-from-py/graph/jump_on_tree.cpp
  - library-checker-submitcode/cpp-from-py/graph/vertex_add_path_sum_hld.cpp
  timestamp: '2026-12-26 10:29:02+09:00'
  verificationStatus: LIBRARY_NO_TESTS
  verifiedWith: []
documentation_of: algorithm_library/cpp-from-py/graph/LCA.cpp
layout: document
redirect_from:
- /library/algorithm_library/cpp-from-py/graph/LCA.cpp
- /library/algorithm_library/cpp-from-py/graph/LCA.cpp.html
title: algorithm_library/cpp-from-py/graph/LCA.cpp
---
