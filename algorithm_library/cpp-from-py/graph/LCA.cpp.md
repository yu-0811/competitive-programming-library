---
data:
  _extendedDependsOn: []
  _extendedRequiredBy:
  - icon: ':warning:'
    path: library-checker-submitcode/cpp-from-py/graph/jump_on_tree.cpp
    title: library-checker-submitcode/cpp-from-py/graph/jump_on_tree.cpp
  - icon: ':warning:'
    path: library-checker-submitcode/cpp-from-py/graph/lca.cpp
    title: library-checker-submitcode/cpp-from-py/graph/lca.cpp
  _extendedVerifiedWith: []
  _isVerificationFailed: false
  _pathExtension: cpp
  _verificationStatusIcon: ':warning:'
  attributes:
    links: []
  bundledCode: "#line 1 \"algorithm_library/cpp-from-py/graph/LCA.cpp\"\n#include\
    \ <bits/stdc++.h>\nusing namespace std;\n\n// \u8FBA\u30EA\u30B9\u30C8\u304B\u3089\
    \u91CD\u8EFD\u5206\u89E3\u3002\u69CB\u7BC9\u30FB\u7A7A\u9593 O(n)\u3001LCA O(log\
    \ n)\u3002\nstruct LCA {\n    vector<int> par, dep, siz, tin, jmp;\n    LCA(int\
    \ n, const vector<pair<int, int>>& edges, int r = 0)\n        : par(n + 1), dep(n\
    \ + 1, -1), siz(n + 1, 1), tin(n + 1), jmp(n + 1, -1) {\n        // \u8449\u3092\
    \u53D6\u308A\u9664\u304F\u3068\u304D\u3001\u6B8B\u3063\u3066\u3044\u308B\u96A3\
    \u63A5\u9802\u70B9\u306E XOR \u304C\u305D\u306E\u8449\u306E\u89AA\u306B\u306A\u308B\
    \u3002\n        vector<int> deg(n + 1), heavy(n + 1, -1), leaves;\n        leaves.reserve(n);\n\
    \        for (auto [u, v] : edges) {\n            ++deg[u];\n            ++deg[v];\n\
    \            par[u] ^= v;\n            par[v] ^= u;\n        }\n        for (int\
    \ u = 0; u <= n; ++u) {\n            if (!deg[u]) par[u] = -1;\n            if\
    \ (deg[u] == 1 && u != r) leaves.push_back(u);\n        }\n        for (size_t\
    \ i = 0; i < leaves.size(); ++i) {\n            int u = leaves[i], v = par[u];\n\
    \            siz[v] += siz[u];\n            if (heavy[v] < 0 || siz[heavy[v]]\
    \ < siz[u]) heavy[v] = u;\n            par[v] ^= u;\n            if (--deg[v]\
    \ == 1 && v != r) leaves.push_back(v);\n        }\n\n        // \u9006\u9806\u306A\
    \u3089\u89AA\u306E\u533A\u9593\u304C\u78BA\u5B9A\u6E08\u307F\u3002\u91CD\u3044\
    \u5B50\u3092\u5148\u982D\u3001\u8EFD\u3044\u5B50\u3092\u672B\u5C3E\u304B\u3089\
    \u8A70\u3081\u308B\u3002\n        par[r] = -1;\n        dep[r] = 0;\n        auto&\
    \ end = deg;\n        end[r] = siz[r];\n        for (auto it = leaves.rbegin();\
    \ it != leaves.rend(); ++it) {\n            int u = *it, v = par[u];\n       \
    \     dep[u] = dep[v] + 1;\n            if (u == heavy[v]) {\n               \
    \ tin[u] = tin[v] + 1;\n                jmp[u] = jmp[v];\n            } else {\n\
    \                end[v] -= siz[u];\n                tin[u] = end[v];\n       \
    \         jmp[u] = v;\n            }\n            end[u] = tin[u] + siz[u];\n\
    \        }\n    }\n    bool is_in_subtree(int u, int v) const { return tin[u]\
    \ <= tin[v] && tin[v] < tin[u] + siz[u]; }\n    int lca(int u, int v) const {\n\
    \        if (tin[u] > tin[v]) swap(u, v);\n        int l = tin[u];\n        if\
    \ (tin[v] < l + siz[u]) return u;\n        do {\n            v = jmp[v];\n   \
    \     } while (l < tin[v]);\n        return v;\n    }\n    int get_distance(int\
    \ u, int v) const { return dep[u] + dep[v] - 2 * dep[lca(u, v)]; }\n    bool is_on_path(int\
    \ u, int v, int via) const {\n        bool a = is_in_subtree(via, u), b = is_in_subtree(via,\
    \ v);\n        return a != b || (a && lca(u, v) == via);\n    }\n};\n"
  code: "#include <bits/stdc++.h>\nusing namespace std;\n\n// \u8FBA\u30EA\u30B9\u30C8\
    \u304B\u3089\u91CD\u8EFD\u5206\u89E3\u3002\u69CB\u7BC9\u30FB\u7A7A\u9593 O(n)\u3001\
    LCA O(log n)\u3002\nstruct LCA {\n    vector<int> par, dep, siz, tin, jmp;\n \
    \   LCA(int n, const vector<pair<int, int>>& edges, int r = 0)\n        : par(n\
    \ + 1), dep(n + 1, -1), siz(n + 1, 1), tin(n + 1), jmp(n + 1, -1) {\n        //\
    \ \u8449\u3092\u53D6\u308A\u9664\u304F\u3068\u304D\u3001\u6B8B\u3063\u3066\u3044\
    \u308B\u96A3\u63A5\u9802\u70B9\u306E XOR \u304C\u305D\u306E\u8449\u306E\u89AA\u306B\
    \u306A\u308B\u3002\n        vector<int> deg(n + 1), heavy(n + 1, -1), leaves;\n\
    \        leaves.reserve(n);\n        for (auto [u, v] : edges) {\n           \
    \ ++deg[u];\n            ++deg[v];\n            par[u] ^= v;\n            par[v]\
    \ ^= u;\n        }\n        for (int u = 0; u <= n; ++u) {\n            if (!deg[u])\
    \ par[u] = -1;\n            if (deg[u] == 1 && u != r) leaves.push_back(u);\n\
    \        }\n        for (size_t i = 0; i < leaves.size(); ++i) {\n           \
    \ int u = leaves[i], v = par[u];\n            siz[v] += siz[u];\n            if\
    \ (heavy[v] < 0 || siz[heavy[v]] < siz[u]) heavy[v] = u;\n            par[v] ^=\
    \ u;\n            if (--deg[v] == 1 && v != r) leaves.push_back(v);\n        }\n\
    \n        // \u9006\u9806\u306A\u3089\u89AA\u306E\u533A\u9593\u304C\u78BA\u5B9A\
    \u6E08\u307F\u3002\u91CD\u3044\u5B50\u3092\u5148\u982D\u3001\u8EFD\u3044\u5B50\
    \u3092\u672B\u5C3E\u304B\u3089\u8A70\u3081\u308B\u3002\n        par[r] = -1;\n\
    \        dep[r] = 0;\n        auto& end = deg;\n        end[r] = siz[r];\n   \
    \     for (auto it = leaves.rbegin(); it != leaves.rend(); ++it) {\n         \
    \   int u = *it, v = par[u];\n            dep[u] = dep[v] + 1;\n            if\
    \ (u == heavy[v]) {\n                tin[u] = tin[v] + 1;\n                jmp[u]\
    \ = jmp[v];\n            } else {\n                end[v] -= siz[u];\n       \
    \         tin[u] = end[v];\n                jmp[u] = v;\n            }\n     \
    \       end[u] = tin[u] + siz[u];\n        }\n    }\n    bool is_in_subtree(int\
    \ u, int v) const { return tin[u] <= tin[v] && tin[v] < tin[u] + siz[u]; }\n \
    \   int lca(int u, int v) const {\n        if (tin[u] > tin[v]) swap(u, v);\n\
    \        int l = tin[u];\n        if (tin[v] < l + siz[u]) return u;\n       \
    \ do {\n            v = jmp[v];\n        } while (l < tin[v]);\n        return\
    \ v;\n    }\n    int get_distance(int u, int v) const { return dep[u] + dep[v]\
    \ - 2 * dep[lca(u, v)]; }\n    bool is_on_path(int u, int v, int via) const {\n\
    \        bool a = is_in_subtree(via, u), b = is_in_subtree(via, v);\n        return\
    \ a != b || (a && lca(u, v) == via);\n    }\n};\n"
  dependsOn: []
  isVerificationFile: false
  path: algorithm_library/cpp-from-py/graph/LCA.cpp
  requiredBy:
  - library-checker-submitcode/cpp-from-py/graph/lca.cpp
  - library-checker-submitcode/cpp-from-py/graph/jump_on_tree.cpp
  timestamp: '2026-12-23 15:38:29+09:00'
  verificationStatus: LIBRARY_NO_TESTS
  verifiedWith: []
documentation_of: algorithm_library/cpp-from-py/graph/LCA.cpp
layout: document
redirect_from:
- /library/algorithm_library/cpp-from-py/graph/LCA.cpp
- /library/algorithm_library/cpp-from-py/graph/LCA.cpp.html
title: algorithm_library/cpp-from-py/graph/LCA.cpp
---
