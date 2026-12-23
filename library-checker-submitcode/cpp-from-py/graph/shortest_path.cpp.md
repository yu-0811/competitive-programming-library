---
data:
  _extendedDependsOn:
  - icon: ':warning:'
    path: algorithm_library/cpp-from-py/graph/CSR.cpp
    title: algorithm_library/cpp-from-py/graph/CSR.cpp
  _extendedRequiredBy: []
  _extendedVerifiedWith: []
  _isVerificationFailed: false
  _pathExtension: cpp
  _verificationStatusIcon: ':warning:'
  attributes:
    links:
    - https://judge.yosupo.jp/problem/shortest_path
  bundledCode: "#line 1 \"library-checker-submitcode/cpp-from-py/graph/shortest_path.cpp\"\
    \n// problem: https://judge.yosupo.jp/problem/shortest_path\n#line 1 \"algorithm_library/cpp-from-py/graph/CSR.cpp\"\
    \n\n\n#include <bits/stdc++.h>\nusing namespace std;\n\npair<vector<int>, vector<int>>\
    \ csr(int N, const vector<pair<int, int>>& graphEdges) {\n    vector<int> start(N\
    \ + 1, 0), endList(graphEdges.size());\n    for (auto [u, v] : graphEdges)\n \
    \       start[u + 1]++;\n    for (int i = 1; i <= N; i++)\n        start[i] +=\
    \ start[i - 1];\n    vector<int> pointer = start;\n    for (auto [u, v] : graphEdges)\n\
    \        endList[pointer[u]++] = v;\n    return {start, endList};\n}\n\ntemplate\
    \ <class Cost = long long> struct Graph {\n    int N, M;\n    vector<int> start;\n\
    \    vector<tuple<int, int, optional<Cost>>> buf;\n    vector<pair<int, optional<Cost>>>\
    \ endList;\n\n    Graph(int n, int m) : N(n + 1), M(m), start(N + 1, 0), endList(m)\
    \ {}\n\n    void add_edge(int u, int v, optional<Cost> cost = nullopt) {\n   \
    \     buf.emplace_back(u, v, cost);\n        if ((int)buf.size() == M) build();\n\
    \    }\n\n    void build() {\n        fill(start.begin(), start.end(), 0);\n \
    \       for (auto& e : buf)\n            ++start[get<0>(e)];\n        partial_sum(start.begin(),\
    \ start.end(), start.begin());\n        for (auto [u, v, c] : buf) {\n       \
    \     start[u]--;\n            endList[start[u]] = {v, c};\n        }\n    }\n\
    \n    vector<pair<int, optional<Cost>>> get_edges(int u) const {\n        return\
    \ vector<pair<int, optional<Cost>>>(endList.begin() + start[u],\n            \
    \                                     endList.begin() + start[u + 1]);\n    }\n\
    };\n\n\n#line 3 \"library-checker-submitcode/cpp-from-py/graph/shortest_path.cpp\"\
    \n\nint main() {\n    ios::sync_with_stdio(false);\n    cin.tie(nullptr);\n\n\
    \    int n, m, s, t;\n    cin >> n >> m >> s >> t;\n    Graph<long long> g(n,\
    \ m);\n    for (int i = 0; i < m; i++) {\n        int u, v;\n        long long\
    \ c;\n        cin >> u >> v >> c;\n        g.add_edge(u, v, c);\n    }\n\n   \
    \ const long long INF = 1e18;\n    vector<long long> dist(n, INF);\n    vector<int>\
    \ prev(n, -1);\n    dist[s] = 0;\n    using P = pair<long long, int>;\n    priority_queue<P,\
    \ vector<P>, greater<P>> hq;\n    hq.emplace(0, s);\n    while (!hq.empty()) {\n\
    \        auto [d, u] = hq.top();\n        hq.pop();\n        if (d > dist[u])\
    \ continue;\n        if (u == t) break;\n        for (const auto& [v, c] : g.get_edges(u))\
    \ {\n            long long nd = d + *c;\n            if (nd < dist[v]) {\n   \
    \             dist[v] = nd;\n                prev[v] = u;\n                hq.emplace(nd,\
    \ v);\n            }\n        }\n    }\n\n    if (dist[t] == INF) {\n        cout\
    \ << -1 << '\\n';\n        return 0;\n    }\n\n    vector<int> path;\n    for\
    \ (int cur = t; cur != -1; cur = prev[cur]) path.push_back(cur);\n    reverse(path.begin(),\
    \ path.end());\n    cout << dist[t] << ' ' << (int)path.size() - 1 << '\\n';\n\
    \    for (int i = 0; i + 1 < (int)path.size(); i++) {\n        cout << path[i]\
    \ << ' ' << path[i + 1] << '\\n';\n    }\n    return 0;\n}\n"
  code: "// problem: https://judge.yosupo.jp/problem/shortest_path\n#include \"algorithm_library/cpp-from-py/graph/CSR.cpp\"\
    \n\nint main() {\n    ios::sync_with_stdio(false);\n    cin.tie(nullptr);\n\n\
    \    int n, m, s, t;\n    cin >> n >> m >> s >> t;\n    Graph<long long> g(n,\
    \ m);\n    for (int i = 0; i < m; i++) {\n        int u, v;\n        long long\
    \ c;\n        cin >> u >> v >> c;\n        g.add_edge(u, v, c);\n    }\n\n   \
    \ const long long INF = 1e18;\n    vector<long long> dist(n, INF);\n    vector<int>\
    \ prev(n, -1);\n    dist[s] = 0;\n    using P = pair<long long, int>;\n    priority_queue<P,\
    \ vector<P>, greater<P>> hq;\n    hq.emplace(0, s);\n    while (!hq.empty()) {\n\
    \        auto [d, u] = hq.top();\n        hq.pop();\n        if (d > dist[u])\
    \ continue;\n        if (u == t) break;\n        for (const auto& [v, c] : g.get_edges(u))\
    \ {\n            long long nd = d + *c;\n            if (nd < dist[v]) {\n   \
    \             dist[v] = nd;\n                prev[v] = u;\n                hq.emplace(nd,\
    \ v);\n            }\n        }\n    }\n\n    if (dist[t] == INF) {\n        cout\
    \ << -1 << '\\n';\n        return 0;\n    }\n\n    vector<int> path;\n    for\
    \ (int cur = t; cur != -1; cur = prev[cur]) path.push_back(cur);\n    reverse(path.begin(),\
    \ path.end());\n    cout << dist[t] << ' ' << (int)path.size() - 1 << '\\n';\n\
    \    for (int i = 0; i + 1 < (int)path.size(); i++) {\n        cout << path[i]\
    \ << ' ' << path[i + 1] << '\\n';\n    }\n    return 0;\n}\n"
  dependsOn:
  - algorithm_library/cpp-from-py/graph/CSR.cpp
  isVerificationFile: false
  path: library-checker-submitcode/cpp-from-py/graph/shortest_path.cpp
  requiredBy: []
  timestamp: '2026-12-23 15:38:29+09:00'
  verificationStatus: LIBRARY_NO_TESTS
  verifiedWith: []
documentation_of: library-checker-submitcode/cpp-from-py/graph/shortest_path.cpp
layout: document
redirect_from:
- /library/library-checker-submitcode/cpp-from-py/graph/shortest_path.cpp
- /library/library-checker-submitcode/cpp-from-py/graph/shortest_path.cpp.html
title: library-checker-submitcode/cpp-from-py/graph/shortest_path.cpp
---
