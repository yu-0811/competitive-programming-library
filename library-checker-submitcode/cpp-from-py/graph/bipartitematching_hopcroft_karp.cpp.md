---
data:
  _extendedDependsOn:
  - icon: ':warning:'
    path: algorithm_library/cpp-from-py/graph/hopcroft_karp.cpp
    title: algorithm_library/cpp-from-py/graph/hopcroft_karp.cpp
  _extendedRequiredBy: []
  _extendedVerifiedWith: []
  _isVerificationFailed: false
  _pathExtension: cpp
  _verificationStatusIcon: ':warning:'
  attributes:
    links:
    - https://judge.yosupo.jp/problem/bipartitematching
  bundledCode: "#line 1 \"library-checker-submitcode/cpp-from-py/graph/bipartitematching_hopcroft_karp.cpp\"\
    \n// problem: https://judge.yosupo.jp/problem/bipartitematching\n#line 1 \"algorithm_library/cpp-from-py/graph/hopcroft_karp.cpp\"\
    \n#include <bits/stdc++.h>\nusing namespace std;\n\n// \u53F3\u9802\u70B9\u306E\
    \u756A\u53F7\u306F [0,m)\u3002\u5DE6\u9802\u70B9\u3054\u3068\u306E\u76F8\u624B\
    \u3092\u8FD4\u3059\u3002\u672A\u30DE\u30C3\u30C1\u306F -1\u3002\nvector<int> hopcroft_karp(const\
    \ vector<vector<int>>& g, int m) {\n    int n = g.size();\n    vector<int> left(n,\
    \ -1), right(m, -1), dist(n), it(n), que, path;\n    while (true) {\n        que.clear();\n\
    \        fill(dist.begin(), dist.end(), -1);\n        fill(it.begin(), it.end(),\
    \ 0);\n        for (int u = 0; u < n; u++)\n            if (left[u] < 0) {\n \
    \               dist[u] = 0;\n                que.push_back(u);\n            }\n\
    \        int limit = n + 1;\n        for (int i = 0; i < (int)que.size(); ++i)\
    \ {\n            int u = que[i];\n            if (dist[u] >= limit) break;\n \
    \           for (int v : g[u]) {\n                int w = right[v];\n        \
    \        if (w < 0)\n                    limit = dist[u] + 1;\n              \
    \  else if (dist[w] < 0) {\n                    dist[w] = dist[u] + 1;\n     \
    \               que.push_back(w);\n                }\n            }\n        }\n\
    \        if (limit > n) return left;\n        // \u6700\u77ED\u5897\u52A0\u8DEF\
    \u3092\u53CD\u5FA9 DFS \u3067\u63A2\u3057\u3001\u7D42\u70B9\u304B\u3089\u9806\u306B\
    \u30DE\u30C3\u30C1\u3092\u53CD\u8EE2\u3059\u308B\u3002\n        for (int s = 0;\
    \ s < n; s++)\n            if (left[s] < 0) {\n                path = {s};\n \
    \               while (!path.empty()) {\n                    int u = path.back();\n\
    \                    if (it[u] == (int)g[u].size()) {\n                      \
    \  dist[u] = -1;\n                        path.pop_back();\n                 \
    \       continue;\n                    }\n                    int v = g[u][it[u]++],\
    \ w = right[v];\n                    if (w < 0) {\n                        if\
    \ (dist[u] + 1 != limit) continue;\n                        while (!path.empty())\
    \ {\n                            int x = path.back();\n                      \
    \      path.pop_back();\n                            right[v] = x;\n         \
    \                   swap(v, left[x]);\n                        }\n           \
    \         } else if (dist[w] == dist[u] + 1 && dist[w] < limit)\n            \
    \            path.push_back(w);\n                }\n            }\n    }\n}\n\
    #line 3 \"library-checker-submitcode/cpp-from-py/graph/bipartitematching_hopcroft_karp.cpp\"\
    \n\nint main() {\n    ios::sync_with_stdio(false);\n    cin.tie(nullptr);\n\n\
    \    int n, m, e;\n    cin >> n >> m >> e;\n    vector<vector<int>> g(n);\n  \
    \  for (int i = 0; i < e; i++) {\n        int u, v;\n        cin >> u >> v;\n\
    \        g[u].push_back(v);\n    }\n    auto p = hopcroft_karp(g, m);\n    vector<pair<int,\
    \ int>> ans;\n    for (int u = 0; u < n; u++) {\n        if (p[u] >= 0) ans.emplace_back(u,\
    \ p[u]);\n    }\n    cout << ans.size() << '\\n';\n    for (auto [u, v] : ans)\
    \ {\n        cout << u << ' ' << v << '\\n';\n    }\n    return 0;\n}\n"
  code: "// problem: https://judge.yosupo.jp/problem/bipartitematching\n#include \"\
    algorithm_library/cpp-from-py/graph/hopcroft_karp.cpp\"\n\nint main() {\n    ios::sync_with_stdio(false);\n\
    \    cin.tie(nullptr);\n\n    int n, m, e;\n    cin >> n >> m >> e;\n    vector<vector<int>>\
    \ g(n);\n    for (int i = 0; i < e; i++) {\n        int u, v;\n        cin >>\
    \ u >> v;\n        g[u].push_back(v);\n    }\n    auto p = hopcroft_karp(g, m);\n\
    \    vector<pair<int, int>> ans;\n    for (int u = 0; u < n; u++) {\n        if\
    \ (p[u] >= 0) ans.emplace_back(u, p[u]);\n    }\n    cout << ans.size() << '\\\
    n';\n    for (auto [u, v] : ans) {\n        cout << u << ' ' << v << '\\n';\n\
    \    }\n    return 0;\n}\n"
  dependsOn:
  - algorithm_library/cpp-from-py/graph/hopcroft_karp.cpp
  isVerificationFile: false
  path: library-checker-submitcode/cpp-from-py/graph/bipartitematching_hopcroft_karp.cpp
  requiredBy: []
  timestamp: '2026-12-23 12:45:38+09:00'
  verificationStatus: LIBRARY_NO_TESTS
  verifiedWith: []
documentation_of: library-checker-submitcode/cpp-from-py/graph/bipartitematching_hopcroft_karp.cpp
layout: document
redirect_from:
- /library/library-checker-submitcode/cpp-from-py/graph/bipartitematching_hopcroft_karp.cpp
- /library/library-checker-submitcode/cpp-from-py/graph/bipartitematching_hopcroft_karp.cpp.html
title: library-checker-submitcode/cpp-from-py/graph/bipartitematching_hopcroft_karp.cpp
---
