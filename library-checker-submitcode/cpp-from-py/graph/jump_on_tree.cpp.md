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
  timestamp: '2026-12-23 12:45:38+09:00'
  verificationStatus: LIBRARY_NO_TESTS
  verifiedWith: []
documentation_of: library-checker-submitcode/cpp-from-py/graph/jump_on_tree.cpp
layout: document
redirect_from:
- /library/library-checker-submitcode/cpp-from-py/graph/jump_on_tree.cpp
- /library/library-checker-submitcode/cpp-from-py/graph/jump_on_tree.cpp.html
title: library-checker-submitcode/cpp-from-py/graph/jump_on_tree.cpp
---
