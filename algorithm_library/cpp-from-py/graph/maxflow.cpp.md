---
data:
  _extendedDependsOn: []
  _extendedRequiredBy:
  - icon: ':warning:'
    path: library-checker-submitcode/cpp-from-py/graph/bipartitematching.cpp
    title: library-checker-submitcode/cpp-from-py/graph/bipartitematching.cpp
  _extendedVerifiedWith: []
  _isVerificationFailed: false
  _pathExtension: cpp
  _verificationStatusIcon: ':warning:'
  attributes:
    links: []
  bundledCode: "#line 1 \"algorithm_library/cpp-from-py/graph/maxflow.cpp\"\n#include\
    \ <bits/stdc++.h>\nusing namespace std;\n\nstruct maxflow_edge {\n    int to,\
    \ rev_idx;\n    long long cap;\n};\n// Dinic \u6CD5\u3002\u6DF1\u3044\u30D1\u30B9\
    \u3067\u3082\u518D\u5E30\u3092\u4F7F\u308F\u306A\u3044\u3002\nstruct maximum_flow\
    \ {\n    int N;\n    vector<vector<maxflow_edge>> G;\n    vector<int> level, it;\n\
    \    explicit maximum_flow(int n) : N(n), G(n + 1), level(n + 1), it(n + 1) {}\n\
    \    void add_edge(int a, int b, long long c) {\n        int i = G[a].size(),\
    \ j = G[b].size();\n        G[a].push_back({b, j + (a == b), c});\n        G[b].push_back({a,\
    \ i, 0});\n    }\n    long long dfs(int v, int goal, long long f) {\n        vector<int>\
    \ path{v};\n        vector<long long> limit{f};\n        while (!path.empty())\
    \ {\n            v = path.back();\n            if (v == goal) {\n            \
    \    long long flow = limit.back();\n                path.pop_back();\n      \
    \          for (int x : path) {\n                    auto& e = G[x][it[x]];\n\
    \                    e.cap -= flow;\n                    G[e.to][e.rev_idx].cap\
    \ += flow;\n                }\n                return flow;\n            }\n \
    \           int& i = it[v];\n            while (i < (int)G[v].size() && (!G[v][i].cap\
    \ || level[G[v][i].to] != level[v] + 1))\n                ++i;\n            if\
    \ (i == (int)G[v].size()) {\n                level[v] = -1;\n                path.pop_back();\n\
    \                limit.pop_back();\n                if (!path.empty()) ++it[path.back()];\n\
    \            } else {\n                auto& e = G[v][i];\n                path.push_back(e.to);\n\
    \                limit.push_back(min(limit.back(), e.cap));\n            }\n \
    \       }\n        return 0;\n    }\n    long long maxflow(int start, int goal)\
    \ {\n        assert(start != goal);\n        long long total = 0;\n        while\
    \ (true) {\n            fill(level.begin(), level.end(), -1);\n            level[start]\
    \ = 0;\n            vector<int> q{start};\n            for (int i = 0; i < (int)q.size()\
    \ && level[goal] < 0; i++) {\n                int v = q[i];\n                for\
    \ (auto& e : G[v])\n                    if (e.cap > 0 && level[e.to] < 0) {\n\
    \                        level[e.to] = level[v] + 1;\n                       \
    \ q.push_back(e.to);\n                    }\n            }\n            if (level[goal]\
    \ < 0) return total;\n            fill(it.begin(), it.end(), 0);\n           \
    \ while (long long flow = dfs(start, goal, LLONG_MAX))\n                total\
    \ += flow;\n        }\n    }\n};\n"
  code: "#include <bits/stdc++.h>\nusing namespace std;\n\nstruct maxflow_edge {\n\
    \    int to, rev_idx;\n    long long cap;\n};\n// Dinic \u6CD5\u3002\u6DF1\u3044\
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
    \ += flow;\n        }\n    }\n};\n"
  dependsOn: []
  isVerificationFile: false
  path: algorithm_library/cpp-from-py/graph/maxflow.cpp
  requiredBy:
  - library-checker-submitcode/cpp-from-py/graph/bipartitematching.cpp
  timestamp: '2026-12-23 12:45:38+09:00'
  verificationStatus: LIBRARY_NO_TESTS
  verifiedWith: []
documentation_of: algorithm_library/cpp-from-py/graph/maxflow.cpp
layout: document
redirect_from:
- /library/algorithm_library/cpp-from-py/graph/maxflow.cpp
- /library/algorithm_library/cpp-from-py/graph/maxflow.cpp.html
title: algorithm_library/cpp-from-py/graph/maxflow.cpp
---
