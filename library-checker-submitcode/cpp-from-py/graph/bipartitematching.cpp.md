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
    \  int to, rev_idx;\n    long long cap;\n};\n// Dinic \u6CD5\u3002CSR \u3068\u975E\
    \u518D\u5E30\u30DE\u30EB\u30C1\u30D1\u30B9 DFS \u3067\u30D6\u30ED\u30C3\u30AD\u30F3\
    \u30B0\u30D5\u30ED\u30FC\u3092\u307E\u3068\u3081\u3066\u6D41\u3059\u3002\nstruct\
    \ maximum_flow {\n    int N;\n    vector<vector<maxflow_edge>> G;\n    vector<int>\
    \ level, it;\n    explicit maximum_flow(int n) : N(n), G(n + 1), level(n + 1),\
    \ it(n + 1) {}\n    void add_edge(int a, int b, long long c) {\n        int i\
    \ = G[a].size(), j = G[b].size();\n        G[a].push_back({b, j + (a == b), c});\n\
    \        G[b].push_back({a, i, 0});\n    }\n    long long maxflow(int start, int\
    \ goal) {\n        assert(start != goal);\n        int n = N + 1;\n        vector<int>\
    \ head(n + 1, 0);\n        for (int u = 0; u < n; ++u) head[u + 1] = head[u] +\
    \ (int)G[u].size();\n        int m = head[n];\n        vector<int> to(m), rev(m);\n\
    \        vector<long long> cap(m);\n        for (int u = 0; u < n; ++u) {\n  \
    \          int base = head[u];\n            for (int j = 0; j < (int)G[u].size();\
    \ ++j) {\n                const auto& e = G[u][j];\n                to[base +\
    \ j] = e.to;\n                cap[base + j] = e.cap;\n                rev[base\
    \ + j] = head[e.to] + e.rev_idx;\n            }\n        }\n\n        long long\
    \ total = 0;\n        vector<int> que(n), st_v(n + 1), st_e(n + 1);\n        vector<long\
    \ long> st_lim(n + 1), st_pushed(n + 1);\n\n        while (true) {\n         \
    \   // start \u304B\u3089 BFS \u3057\u3066\u5C64\u5316\u3057\u3001goal \u306B\u5230\
    \u9054\u3057\u305F\u3089\u63A2\u7D22\u3092\u6253\u3061\u5207\u308B\u3002\n   \
    \         fill(level.begin(), level.end(), -1);\n            level[start] = 0;\n\
    \            int qh = 0, qt = 0;\n            que[qt++] = start;\n           \
    \ while (qh < qt) {\n                int v = que[qh++];\n                int lv\
    \ = level[v] + 1;\n                for (int e = head[v]; e < head[v + 1]; ++e)\
    \ {\n                    if (cap[e] > 0) {\n                        int u = to[e];\n\
    \                        if (level[u] < 0) {\n                            level[u]\
    \ = lv;\n                            if (u == goal) break;\n                 \
    \           que[qt++] = u;\n                        }\n                    }\n\
    \                }\n                if (level[goal] >= 0) break;\n           \
    \ }\n            if (level[goal] < 0) break;\n\n            // goal \u304B\u3089\
    \ start \u3078\u9006\u5411\u304D\u975E\u518D\u5E30\u30DE\u30EB\u30C1\u30D1\u30B9\
    \ DFS \u3067\u30D6\u30ED\u30C3\u30AD\u30F3\u30B0\u30D5\u30ED\u30FC\u3092\u6D41\
    \u3059\u3002\n            copy(head.begin(), head.begin() + n, it.begin());\n\
    \            int sp = 0;\n            st_v[0] = goal;\n            st_lim[0] =\
    \ LLONG_MAX;\n            st_pushed[0] = 0;\n            while (sp >= 0) {\n \
    \               int v = st_v[sp];\n                if (v == start) {\n       \
    \             long long f = st_lim[sp];\n                    --sp;\n         \
    \           int e = st_e[sp], re = rev[e];\n                    cap[re] -= f;\n\
    \                    cap[e] += f;\n                    st_pushed[sp] += f;\n \
    \                   if (cap[re] == 0) it[st_v[sp]] = e + 1;\n                \
    \    continue;\n                }\n                long long rem = st_lim[sp]\
    \ - st_pushed[sp];\n                if (rem == 0) {\n                    long\
    \ long f = st_pushed[sp];\n                    --sp;\n                    if (sp\
    \ >= 0) {\n                        int e = st_e[sp], re = rev[e];\n          \
    \              cap[re] -= f;\n                        cap[e] += f;\n         \
    \               st_pushed[sp] += f;\n                        if (cap[re] == 0)\
    \ it[st_v[sp]] = e + 1;\n                    }\n                    continue;\n\
    \                }\n                int e = it[v], end_e = head[v + 1], lv = level[v]\
    \ - 1;\n                while (e < end_e && (level[to[e]] != lv || cap[rev[e]]\
    \ == 0)) ++e;\n                if (e < end_e) {\n                    it[v] = e;\n\
    \                    st_e[sp] = e;\n                    ++sp;\n              \
    \      st_v[sp] = to[e];\n                    st_lim[sp] = min(rem, cap[rev[e]]);\n\
    \                    st_pushed[sp] = 0;\n                } else {\n          \
    \          it[v] = end_e;\n                    level[v] = n;\n               \
    \     long long f = st_pushed[sp];\n                    --sp;\n              \
    \      if (sp >= 0) {\n                        int pe = st_e[sp], re = rev[pe];\n\
    \                        if (f > 0) {\n                            cap[re] -=\
    \ f;\n                            cap[pe] += f;\n                            st_pushed[sp]\
    \ += f;\n                        }\n                        it[st_v[sp]] = pe\
    \ + 1;\n                    }\n                }\n            }\n            total\
    \ += st_pushed[0];\n        }\n\n        for (int u = 0; u < n; ++u) {\n     \
    \       int base = head[u];\n            for (int j = 0; j < (int)G[u].size();\
    \ ++j) G[u][j].cap = cap[base + j];\n        }\n        return total;\n    }\n\
    };\n#line 3 \"library-checker-submitcode/cpp-from-py/graph/bipartitematching.cpp\"\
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
  timestamp: '2026-12-23 15:38:29+09:00'
  verificationStatus: LIBRARY_NO_TESTS
  verifiedWith: []
documentation_of: library-checker-submitcode/cpp-from-py/graph/bipartitematching.cpp
layout: document
redirect_from:
- /library/library-checker-submitcode/cpp-from-py/graph/bipartitematching.cpp
- /library/library-checker-submitcode/cpp-from-py/graph/bipartitematching.cpp.html
title: library-checker-submitcode/cpp-from-py/graph/bipartitematching.cpp
---
