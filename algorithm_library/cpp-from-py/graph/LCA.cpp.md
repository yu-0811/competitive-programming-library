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
    \ n, const vector<pair<int, int>>& edges, int r = 0)\n        : par(n + 1, -1),\
    \ dep(n + 1, -1), siz(n + 1, 1), tin(n + 1), jmp(n + 1, -1) {\n        vector<vector<int>>\
    \ g(n + 1);\n        for (auto [u, v] : edges) {\n            g[u].push_back(v);\n\
    \            g[v].push_back(u);\n        }\n        vector<int> ord{r}, heavy(n\
    \ + 1, -1);\n        dep[r] = 0;\n        for (int i = 0; i < (int)ord.size();\
    \ ++i) {\n            int v = ord[i];\n            for (int u : g[v])\n      \
    \          if (u != par[v]) {\n                    par[u] = v;\n             \
    \       dep[u] = dep[v] + 1;\n                    ord.push_back(u);\n        \
    \        }\n        }\n        for (int i = int(ord.size()) - 1; i > 0; --i) {\n\
    \            int u = ord[i], v = par[u];\n            siz[v] += siz[u];\n    \
    \        if (heavy[v] < 0 || siz[heavy[v]] < siz[u]) heavy[v] = u;\n        }\n\
    \        int t = 0;\n        vector<int> st{r};\n        while (!st.empty()) {\n\
    \            int v = st.back();\n            st.pop_back();\n            tin[v]\
    \ = t++;\n            for (int u : g[v])\n                if (u != par[v] && u\
    \ != heavy[v]) {\n                    jmp[u] = v;\n                    st.push_back(u);\n\
    \                }\n            if (heavy[v] != -1) {\n                jmp[heavy[v]]\
    \ = jmp[v];\n                st.push_back(heavy[v]);\n            }\n        }\n\
    \    }\n    bool is_in_subtree(int u, int v) const { return tin[u] <= tin[v] &&\
    \ tin[v] < tin[u] + siz[u]; }\n    int lca(int u, int v) const {\n        if (tin[u]\
    \ > tin[v]) swap(u, v);\n        if (is_in_subtree(u, v)) return u;\n        while\
    \ (tin[u] < tin[v])\n            v = jmp[v];\n        return v;\n    }\n    int\
    \ get_distance(int u, int v) const { return dep[u] + dep[v] - 2 * dep[lca(u, v)];\
    \ }\n    bool is_on_path(int u, int v, int via) const {\n        bool a = is_in_subtree(via,\
    \ u), b = is_in_subtree(via, v);\n        return a != b || (a && lca(u, v) ==\
    \ via);\n    }\n};\n"
  code: "#include <bits/stdc++.h>\nusing namespace std;\n\n// \u8FBA\u30EA\u30B9\u30C8\
    \u304B\u3089\u91CD\u8EFD\u5206\u89E3\u3002\u69CB\u7BC9\u30FB\u7A7A\u9593 O(n)\u3001\
    LCA O(log n)\u3002\nstruct LCA {\n    vector<int> par, dep, siz, tin, jmp;\n \
    \   LCA(int n, const vector<pair<int, int>>& edges, int r = 0)\n        : par(n\
    \ + 1, -1), dep(n + 1, -1), siz(n + 1, 1), tin(n + 1), jmp(n + 1, -1) {\n    \
    \    vector<vector<int>> g(n + 1);\n        for (auto [u, v] : edges) {\n    \
    \        g[u].push_back(v);\n            g[v].push_back(u);\n        }\n     \
    \   vector<int> ord{r}, heavy(n + 1, -1);\n        dep[r] = 0;\n        for (int\
    \ i = 0; i < (int)ord.size(); ++i) {\n            int v = ord[i];\n          \
    \  for (int u : g[v])\n                if (u != par[v]) {\n                  \
    \  par[u] = v;\n                    dep[u] = dep[v] + 1;\n                   \
    \ ord.push_back(u);\n                }\n        }\n        for (int i = int(ord.size())\
    \ - 1; i > 0; --i) {\n            int u = ord[i], v = par[u];\n            siz[v]\
    \ += siz[u];\n            if (heavy[v] < 0 || siz[heavy[v]] < siz[u]) heavy[v]\
    \ = u;\n        }\n        int t = 0;\n        vector<int> st{r};\n        while\
    \ (!st.empty()) {\n            int v = st.back();\n            st.pop_back();\n\
    \            tin[v] = t++;\n            for (int u : g[v])\n                if\
    \ (u != par[v] && u != heavy[v]) {\n                    jmp[u] = v;\n        \
    \            st.push_back(u);\n                }\n            if (heavy[v] !=\
    \ -1) {\n                jmp[heavy[v]] = jmp[v];\n                st.push_back(heavy[v]);\n\
    \            }\n        }\n    }\n    bool is_in_subtree(int u, int v) const {\
    \ return tin[u] <= tin[v] && tin[v] < tin[u] + siz[u]; }\n    int lca(int u, int\
    \ v) const {\n        if (tin[u] > tin[v]) swap(u, v);\n        if (is_in_subtree(u,\
    \ v)) return u;\n        while (tin[u] < tin[v])\n            v = jmp[v];\n  \
    \      return v;\n    }\n    int get_distance(int u, int v) const { return dep[u]\
    \ + dep[v] - 2 * dep[lca(u, v)]; }\n    bool is_on_path(int u, int v, int via)\
    \ const {\n        bool a = is_in_subtree(via, u), b = is_in_subtree(via, v);\n\
    \        return a != b || (a && lca(u, v) == via);\n    }\n};\n"
  dependsOn: []
  isVerificationFile: false
  path: algorithm_library/cpp-from-py/graph/LCA.cpp
  requiredBy:
  - library-checker-submitcode/cpp-from-py/graph/lca.cpp
  - library-checker-submitcode/cpp-from-py/graph/jump_on_tree.cpp
  timestamp: '2026-12-23 12:45:38+09:00'
  verificationStatus: LIBRARY_NO_TESTS
  verifiedWith: []
documentation_of: algorithm_library/cpp-from-py/graph/LCA.cpp
layout: document
redirect_from:
- /library/algorithm_library/cpp-from-py/graph/LCA.cpp
- /library/algorithm_library/cpp-from-py/graph/LCA.cpp.html
title: algorithm_library/cpp-from-py/graph/LCA.cpp
---
