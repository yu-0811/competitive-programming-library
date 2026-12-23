---
data:
  _extendedDependsOn:
  - icon: ':warning:'
    path: algorithm_library/cpp-from-py/graph/maxflow.cpp
    title: algorithm_library/cpp-from-py/graph/maxflow.cpp
  _extendedRequiredBy: []
  _extendedVerifiedWith: []
  _isVerificationFailed: false
  _pathExtension: cpp
  _verificationStatusIcon: ':warning:'
  attributes:
    links:
    - https://judge.yosupo.jp/problem/bipartitematching
  bundledCode: "#line 1 \"library-checker-submitcode/cpp-from-py/graph/bipartitematching.cpp\"\
    \n// problem: https://judge.yosupo.jp/problem/bipartitematching\n#line 1 \"algorithm_library/cpp-from-py/graph/maxflow.cpp\"\
    \n#include <bits/stdc++.h>\nusing namespace std;\n\nstruct maxflow_edge {\n  \
    \  int to, rev_idx;\n    long long cap;\n};\n// Dinic \u6CD5\u3002\u6DF1\u3044\
    \u30D1\u30B9\u3067\u3082\u518D\u5E30\u3092\u4F7F\u308F\u306A\u3044\u3002\nstruct\
    \ maximum_flow {\n    int N;\n    vector<vector<maxflow_edge>> G;\n    vector<int>\
    \ level, it;\n    explicit maximum_flow(int n) : N(n), G(n + 1), level(n + 1),\
    \ it(n + 1) {}\n    void add_edge(int a, int b, long long c) {\n        int i\
    \ = G[a].size(), j = G[b].size();\n        G[a].push_back({b, j + (a == b), c});\n\
    \        G[b].push_back({a, i, 0});\n    }\n    long long dfs(int v, int goal,\
    \ long long f) {\n        vector<int> path{v};\n        vector<long long> limit{f};\n\
    \        while (!path.empty()) {\n            v = path.back();\n            if\
    \ (v == goal) {\n                long long flow = limit.back();\n            \
    \    path.pop_back();\n                for (int x : path) {\n                \
    \    auto& e = G[x][it[x]];\n                    e.cap -= flow;\n            \
    \        G[e.to][e.rev_idx].cap += flow;\n                }\n                return\
    \ flow;\n            }\n            int& i = it[v];\n            while (i < (int)G[v].size()\
    \ && (!G[v][i].cap || level[G[v][i].to] != level[v] + 1))\n                ++i;\n\
    \            if (i == (int)G[v].size()) {\n                level[v] = -1;\n  \
    \              path.pop_back();\n                limit.pop_back();\n         \
    \       if (!path.empty()) ++it[path.back()];\n            } else {\n        \
    \        auto& e = G[v][i];\n                path.push_back(e.to);\n         \
    \       limit.push_back(min(limit.back(), e.cap));\n            }\n        }\n\
    \        return 0;\n    }\n    long long maxflow(int start, int goal) {\n    \
    \    assert(start != goal);\n        long long total = 0;\n        while (true)\
    \ {\n            fill(level.begin(), level.end(), -1);\n            level[start]\
    \ = 0;\n            vector<int> q{start};\n            for (int i = 0; i < (int)q.size()\
    \ && level[goal] < 0; i++) {\n                int v = q[i];\n                for\
    \ (auto& e : G[v])\n                    if (e.cap > 0 && level[e.to] < 0) {\n\
    \                        level[e.to] = level[v] + 1;\n                       \
    \ q.push_back(e.to);\n                    }\n            }\n            if (level[goal]\
    \ < 0) return total;\n            fill(it.begin(), it.end(), 0);\n           \
    \ while (long long flow = dfs(start, goal, LLONG_MAX))\n                total\
    \ += flow;\n        }\n    }\n};\n#line 3 \"library-checker-submitcode/cpp-from-py/graph/bipartitematching.cpp\"\
    \n\nint main() {\n    ios::sync_with_stdio(false);\n    cin.tie(nullptr);\n\n\
    \    int L, R, M;\n    cin >> L >> R >> M;\n    int source = L + R, sink = L +\
    \ R + 1;\n    maximum_flow flow(L + R + 2);\n    vector<tuple<int, int, int>>\
    \ edges;\n    edges.reserve(M);\n    for (int i = 0; i < M; i++) {\n        int\
    \ u, v;\n        cin >> u >> v;\n        flow.add_edge(u, L + v, 1);\n       \
    \ edges.emplace_back(u, v, (int)flow.G[u].size() - 1);\n    }\n    for (int u\
    \ = 0; u < L; u++) {\n        flow.add_edge(source, u, 1);\n    }\n    for (int\
    \ v = 0; v < R; v++) {\n        flow.add_edge(L + v, sink, 1);\n    }\n    cout\
    \ << flow.maxflow(source, sink) << '\\n';\n    for (auto [u, v, idx] : edges)\
    \ {\n        if (flow.G[u][idx].cap == 0) {\n            cout << u << ' ' << v\
    \ << '\\n';\n        }\n    }\n    return 0;\n}\n"
  code: "// problem: https://judge.yosupo.jp/problem/bipartitematching\n#include \"\
    algorithm_library/cpp-from-py/graph/maxflow.cpp\"\n\nint main() {\n    ios::sync_with_stdio(false);\n\
    \    cin.tie(nullptr);\n\n    int L, R, M;\n    cin >> L >> R >> M;\n    int source\
    \ = L + R, sink = L + R + 1;\n    maximum_flow flow(L + R + 2);\n    vector<tuple<int,\
    \ int, int>> edges;\n    edges.reserve(M);\n    for (int i = 0; i < M; i++) {\n\
    \        int u, v;\n        cin >> u >> v;\n        flow.add_edge(u, L + v, 1);\n\
    \        edges.emplace_back(u, v, (int)flow.G[u].size() - 1);\n    }\n    for\
    \ (int u = 0; u < L; u++) {\n        flow.add_edge(source, u, 1);\n    }\n   \
    \ for (int v = 0; v < R; v++) {\n        flow.add_edge(L + v, sink, 1);\n    }\n\
    \    cout << flow.maxflow(source, sink) << '\\n';\n    for (auto [u, v, idx] :\
    \ edges) {\n        if (flow.G[u][idx].cap == 0) {\n            cout << u << '\
    \ ' << v << '\\n';\n        }\n    }\n    return 0;\n}\n"
  dependsOn:
  - algorithm_library/cpp-from-py/graph/maxflow.cpp
  isVerificationFile: false
  path: library-checker-submitcode/cpp-from-py/graph/bipartitematching.cpp
  requiredBy: []
  timestamp: '2026-12-23 12:45:38+09:00'
  verificationStatus: LIBRARY_NO_TESTS
  verifiedWith: []
documentation_of: library-checker-submitcode/cpp-from-py/graph/bipartitematching.cpp
layout: document
redirect_from:
- /library/library-checker-submitcode/cpp-from-py/graph/bipartitematching.cpp
- /library/library-checker-submitcode/cpp-from-py/graph/bipartitematching.cpp.html
title: library-checker-submitcode/cpp-from-py/graph/bipartitematching.cpp
---
